"""Enforced per-source acquisition deadlines, without real network access."""

from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import os
import signal
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
FETCH_SCRIPT = ROOT / "scripts" / "fetch.py"
INGEST_SCRIPT = ROOT / "scripts" / "ingest.py"
PUBLIC_IP = "93.184.215.14"


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


fetch = _load("fetch", FETCH_SCRIPT)
ingest = _load("ingest", INGEST_SCRIPT)
fetch.resolve = lambda host: {PUBLIC_IP}


def _alive(pid: int) -> bool:
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    stat = Path(f"/proc/{pid}/stat")
    return not (stat.exists() and stat.read_text().split()[2] == "Z")


def _wait_dead(pid: int, timeout: float = 3.0) -> bool:
    end = time.monotonic() + timeout
    while time.monotonic() < end:
        if not _alive(pid):
            return True
        time.sleep(0.05)
    return not _alive(pid)


class TimeoutValueTests(unittest.TestCase):
    def test_default_is_fifteen_seconds(self):
        self.assertEqual(15.0, fetch.DEFAULT_ACQUISITION_TIMEOUT)
        parsed = fetch._parse_args(["sources", "paper", "https://example.test/x"])
        self.assertEqual(15.0, parsed[4])
        self.assertEqual(15.0, ingest._parse_args(["sources", "--file", "a.txt"]).timeout)

    def test_explicit_override_is_used(self):
        self.assertEqual(0.25, fetch._parse_args(
            ["sources", "paper", "https://example.test/x", "--timeout", "0.25"])[4])
        self.assertEqual(0.5, fetch._parse_args(
            ["sources", "paper", "https://example.test/x", "--timeout=0.5"])[4])
        parsed = fetch._parse_args(
            ["sources", "paper", "https://example.test/x", "--no-fallback", "--timeout", "0.6"])
        self.assertEqual((False, 0.6), (parsed[3], parsed[4]))
        self.assertEqual(0.75, ingest._parse_args(
            ["sources", "--file", "a.txt", "--timeout", "0.75"]).timeout)

    def test_invalid_values_are_rejected(self):
        for value in ("0", "-1", "-0.5", "nan", "inf", "-inf", "", "soon", "1e999"):
            with self.subTest(value=value):
                with self.assertRaises(fetch.acquisition_deadline.TimeoutValueError):
                    fetch._parse_args(["sources", "paper", "https://example.test/x", "--timeout", value])
                with contextlib.redirect_stderr(io.StringIO()):
                    with self.assertRaises(SystemExit) as raised:
                        ingest._parse_args(["sources", "--file", "a.txt", "--timeout", value])
                self.assertNotEqual(0, raised.exception.code)

    def test_missing_value_is_rejected(self):
        with self.assertRaises(fetch.acquisition_deadline.TimeoutValueError):
            fetch._parse_args(["sources", "paper", "https://example.test/x", "--timeout"])

    def test_invalid_timeout_stops_cli_before_acquisition(self):
        with tempfile.TemporaryDirectory() as tmp:
            sources = Path(tmp) / "sources"
            sources.mkdir()
            err = io.StringIO()
            argv = [str(FETCH_SCRIPT), str(sources), "paper", "https://example.test/x", "--timeout", "0"]
            with patch.object(fetch, "download") as download, \
                    patch.object(sys, "argv", argv), contextlib.redirect_stderr(err):
                self.assertEqual(2, fetch.main())
            download.assert_not_called()
            self.assertIn("--timeout", err.getvalue())

    def test_malformed_url_and_name_stay_failures_not_flags(self):
        with tempfile.TemporaryDirectory() as tmp:
            sources = Path(tmp) / "sources"
            sources.mkdir()
            cases = (
                ["paper", "-o/tmp/x", "--timeout", "0.5"],
                ["paper", "--timeout"],
                ["--timeout", "https://example.test/x"],
            )
            for args in cases:
                with self.subTest(args=args):
                    out = io.StringIO()
                    argv = [str(FETCH_SCRIPT), str(sources), *args]
                    with patch.object(sys, "argv", argv), contextlib.redirect_stdout(out):
                        self.assertEqual(1, fetch.main())
                    self.assertIn("FAIL", out.getvalue())
                    self.assertEqual([], list(sources.iterdir()))


class SupervisorAccountingTests(unittest.TestCase):
    def test_interrupted_supervisor_terminates_worker_before_propagating(self):
        from unittest.mock import Mock
        proc = Mock(pid=987654321)
        proc.join.side_effect = KeyboardInterrupt
        context = Mock()
        context.Process.return_value = proc
        deadline = fetch.acquisition_deadline
        with patch.object(deadline, "_context", return_value=context), \
                patch.object(deadline, "_terminate") as terminate:
            with self.assertRaises(KeyboardInterrupt):
                deadline.run_supervised(None, (), 1.0)
        terminate.assert_called_once_with(proc)

    @unittest.skipIf(os.name == "nt", "POSIX process group cleanup")
    def test_successful_worker_does_not_leave_descendants(self):
        with tempfile.TemporaryDirectory() as tmp:
            pidfile = Path(tmp) / "child.pid"

            def worker():
                child_pid = os.fork()
                if child_pid == 0:
                    os.execl(sys.executable, sys.executable, "-c", "import time; time.sleep(30)")
                pidfile.write_text(str(child_pid), encoding="utf-8")

            outcome = fetch.acquisition_deadline.run_supervised(worker, (), 2.0)
            self.assertFalse(outcome.timed_out)
            pid = int(pidfile.read_text(encoding="utf-8"))
            try:
                self.assertTrue(_wait_dead(pid))
            finally:
                if _alive(pid):
                    os.kill(pid, signal.SIGKILL)

    def test_startup_consumes_the_same_deadline(self):
        from unittest.mock import Mock
        proc = Mock(pid=987654321, exitcode=0)
        proc.is_alive.return_value = False
        context = Mock()
        context.Process.return_value = proc
        deadline = fetch.acquisition_deadline
        with patch.object(deadline, "_context", return_value=context), \
                patch.object(deadline.time, "monotonic", side_effect=[10.0, 10.4, 10.5]), \
                patch.object(deadline.os, "killpg", create=True):
            outcome = deadline.run_supervised(None, (), 1.0)
        self.assertFalse(outcome.timed_out)
        self.assertAlmostEqual(0.6, proc.join.call_args.args[0])

    def test_completed_worker_past_deadline_is_not_accepted(self):
        from unittest.mock import Mock
        proc = Mock(pid=987654321, exitcode=0)
        proc.is_alive.return_value = False
        context = Mock()
        context.Process.return_value = proc
        deadline = fetch.acquisition_deadline
        with patch.object(deadline, "_context", return_value=context), \
                patch.object(deadline.time, "monotonic", side_effect=[10.0, 11.2, 11.3]), \
                patch.object(deadline, "_terminate") as terminate:
            outcome = deadline.run_supervised(None, (), 1.0)
        self.assertTrue(outcome.timed_out)
        self.assertEqual(0.0, proc.join.call_args.args[0])
        terminate.assert_called_once_with(proc)


class FetchDeadlineTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.sources = self.root / "sources"
        self.sources.mkdir()
        self.out = io.StringIO()
        self.stack = contextlib.ExitStack()
        self.addCleanup(self.stack.close)
        self.stack.enter_context(contextlib.redirect_stdout(self.out))

    def run_fetch(self, url="https://example.test/x", extra=()):
        argv = [str(FETCH_SCRIPT), str(self.sources), "paper", url, *extra]
        with patch.object(sys, "argv", argv):
            started = time.monotonic()
            code = fetch.main()
            return code, time.monotonic() - started

    def assert_no_work_left(self):
        self.assertEqual([], list(self.sources.iterdir()))

    def test_default_reaches_supervisor_without_waiting(self):
        with patch.object(fetch, "_run_supervised_fetch", return_value=0) as run:
            code, _ = self.run_fetch()
        self.assertEqual(0, code)
        self.assertEqual(15.0, run.call_args.kwargs["timeout"])

    def test_explicit_timeout_reaches_supervisor(self):
        with patch.object(fetch, "_run_supervised_fetch", return_value=0) as run:
            code, _ = self.run_fetch(extra=("--timeout", "0.4"))
        self.assertEqual(0, code)
        self.assertEqual(0.4, run.call_args.kwargs["timeout"])

    def test_fast_success_publishes(self):
        body = ("Verified source text. " * 400).encode()
        with patch.object(fetch, "download", return_value=(body, "text/plain")):
            code, elapsed = self.run_fetch(extra=("--timeout", "2"))
        self.assertEqual(0, code)
        self.assertLess(elapsed, 2.0)
        self.assertIn("OK\tpaper", self.out.getvalue())
        self.assertIn("Verified source text.", (self.sources / "paper.md").read_text(encoding="utf-8"))

    def test_blocked_acquisition_times_out_without_waiting_for_default(self):
        def blocked(*args, **kwargs):
            time.sleep(30)

        with patch.object(fetch, "download", side_effect=blocked):
            code, elapsed = self.run_fetch(extra=("--timeout", "0.35"))
        self.assertNotEqual(0, code)
        self.assertLess(elapsed, 3.0)
        self.assertIn("TIMEOUT\tpaper", self.out.getvalue())
        self.assert_no_work_left()

    def test_timeout_is_logged_with_nonzero_status(self):
        def blocked(*args, **kwargs):
            time.sleep(30)

        with patch.object(fetch, "download", side_effect=blocked):
            code, _ = self.run_fetch(extra=("--timeout", "0.3"))
        self.assertNotEqual(0, code)
        log = (self.root / "fetch-log.jsonl").read_text(encoding="utf-8").splitlines()
        entry = json.loads(log[-1])
        self.assertEqual("TIMEOUT", entry["status"])
        self.assertEqual("paper", entry["name"])

    def test_budget_is_cumulative_across_stages(self):
        def slow_download(*args, **kwargs):
            time.sleep(0.18)
            return b"<html><body>" + b"x" * 5000 + b"</body></html>", "text/html"

        def slow_conversion(url, out, *args, **kwargs):
            time.sleep(0.18)
            text = "Converted source text. " * 300
            Path(out).write_text(text, encoding="utf-8")
            return text

        with patch.object(fetch, "download", side_effect=slow_download), \
                patch.object(fetch, "html_to_md", side_effect=slow_conversion), \
                patch.object(fetch, "pdf_save", return_value=False):
            code, elapsed = self.run_fetch(extra=("--timeout", "0.3"))
        self.assertNotEqual(0, code)
        self.assertLess(elapsed, 2.0)
        self.assertIn("TIMEOUT", self.out.getvalue())
        self.assert_no_work_left()

    def test_stalled_conversion_times_out(self):
        def stalled(*args, **kwargs):
            time.sleep(30)

        with patch.object(fetch, "download", return_value=(b"<html>" + b"x" * 5000 + b"</html>", "text/html")), \
                patch.object(fetch, "html_to_md", side_effect=stalled), \
                patch.object(fetch, "pdf_save", return_value=False):
            code, elapsed = self.run_fetch(extra=("--timeout", "0.3"))
        self.assertNotEqual(0, code)
        self.assertLess(elapsed, 3.0)
        self.assertIn("TIMEOUT", self.out.getvalue())
        self.assert_no_work_left()

    def test_fallback_does_not_reset_download_budget(self):
        reached_fallback = self.root / "fallback-reached"

        def first_attempt(*args, **kwargs):
            time.sleep(0.18)
            raise OSError("first route unavailable")

        def fallback(*args, **kwargs):
            reached_fallback.write_text("yes", encoding="utf-8")
            time.sleep(0.18)
            return None

        with patch.object(fetch, "download", side_effect=first_attempt), \
                patch.object(fetch, "_try_hal_document", return_value=None), \
                patch.object(fetch, "_try_oa_fallback", side_effect=fallback):
            code, _ = self.run_fetch(
                url="https://doi.org/10.1234/example", extra=("--timeout", "0.3"),
            )
        self.assertTrue(reached_fallback.exists())
        self.assertNotEqual(0, code)
        self.assertIn("TIMEOUT", self.out.getvalue())
        self.assert_no_work_left()

    def test_stalled_converter_descendant_is_terminated(self):
        pidfile = self.root / "converter.pid"
        script = ("import json, os, subprocess, sys, time;"
                  "child = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)']);"
                  "open(sys.argv[1], 'w').write(json.dumps([os.getpid(), child.pid]));"
                  "time.sleep(60)")

        def converter(*args, **kwargs):
            fetch.run_tool([sys.executable, "-c", script, str(pidfile)])
            return b"", ""

        with patch.object(fetch, "download", side_effect=converter):
            code, elapsed = self.run_fetch(extra=("--timeout", "1.0"))
        self.assertNotEqual(0, code)
        self.assertLess(elapsed, 4.0)
        self.assertTrue(pidfile.exists())
        pids = json.loads(pidfile.read_text())
        try:
            for pid in pids:
                self.assertTrue(_wait_dead(pid), f"converter descendant {pid} survived the deadline")
        finally:
            for pid in pids:
                if _alive(pid):
                    os.kill(pid, signal.SIGKILL)

    def test_expired_replacement_preserves_valid_sources(self):
        (self.sources / "paper.md").write_bytes(b"Original verified source\n" * 200)
        (self.sources / "paper.pdf").write_bytes(b"%PDF-1.4\noriginal")

        def blocked(*args, **kwargs):
            time.sleep(30)

        with patch.object(fetch, "download", side_effect=blocked):
            code, _ = self.run_fetch(extra=("--timeout", "0.3"))
        self.assertNotEqual(0, code)
        self.assertEqual(b"Original verified source\n" * 200,
                         (self.sources / "paper.md").read_bytes())
        self.assertEqual(b"%PDF-1.4\noriginal", (self.sources / "paper.pdf").read_bytes())
        self.assertFalse(any(p.is_dir() for p in self.sources.iterdir()))

    def test_timely_replacement_is_published(self):
        (self.sources / "paper.md").write_bytes(b"old")
        body = ("Replacement verified source text. " * 300).encode()
        with patch.object(fetch, "download", return_value=(body, "text/plain")):
            code, _ = self.run_fetch(extra=("--timeout", "2"))
        self.assertEqual(0, code)
        self.assertIn("Replacement verified source text.",
                      (self.sources / "paper.md").read_text(encoding="utf-8"))


class IngestDeadlineTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.inbox = self.root / "inbox"
        self.inbox.mkdir()
        self.sources = self.root / "sources"
        self.sources.mkdir()
        self.out = io.StringIO()
        self.stack = contextlib.ExitStack()
        self.addCleanup(self.stack.close)
        self.stack.enter_context(contextlib.redirect_stdout(self.out))

    def test_first_file_creates_missing_destination(self):
        self.sources.rmdir()
        source = self.inbox / "good.txt"
        source.write_text("Verified source text. " * 400, encoding="utf-8")
        self.assertEqual(0, ingest.main([
            str(self.sources), "--file", str(source), "--timeout", "2",
        ]))
        self.assertTrue((self.sources / "good.md").is_file())

    def test_real_destination_cannot_be_reingested_or_moved(self):
        source = self.sources / "existing.txt"
        original = ("Verified source text. " * 400).encode()
        source.write_bytes(original)
        self.assertNotEqual(0, ingest.main([
            str(self.sources), "--file", str(source), "--move-processed",
            "--timeout", "2",
        ]))
        self.assertIn("FAIL", self.out.getvalue())
        self.assertEqual(original, source.read_bytes())
        self.assertFalse((self.sources / "_processed").exists())
        self.assertFalse((self.sources / "existing.md").exists())

    @unittest.skipIf(os.name == "nt", "POSIX symlink containment fixture")
    def test_link_into_real_destination_is_rejected(self):
        source = self.sources / "existing.txt"
        source.write_text("Verified source text. " * 400, encoding="utf-8")
        link = self.inbox / "linked.txt"
        link.symlink_to(source)
        self.assertNotEqual(0, ingest.main([
            str(self.sources), "--file", str(link), "--timeout", "2",
        ]))
        self.assertIn("FAIL", self.out.getvalue())
        self.assertFalse((self.sources / "linked.md").exists())

    def test_fast_file_is_published(self):
        (self.inbox / "good.txt").write_text("本文です。" * 1000, encoding="utf-8")
        started = time.monotonic()
        code = ingest.main([str(self.sources), "--file", str(self.inbox / "good.txt"),
                            "--timeout", "2"])
        self.assertEqual(0, code)
        self.assertLess(time.monotonic() - started, 2.0)
        self.assertTrue((self.sources / "good.md").exists())
        self.assertIn("OK\tgood", self.out.getvalue())

    def test_each_file_gets_its_own_budget(self):
        (self.inbox / "a_slow.txt").write_text("slow", encoding="utf-8")
        (self.inbox / "z_fast.txt").write_text("fast", encoding="utf-8")

        def fake_ingest(src, destination, **kwargs):
            destination = Path(destination)
            if src.name == "a_slow.txt":
                (destination / "a_slow.md").write_text("slow", encoding="utf-8")
                print(f"OK\ta_slow\t{destination / 'a_slow.md'}\t4\tslow")
                time.sleep(30)
            name = src.stem
            (destination / f"{name}.md").write_text("fast", encoding="utf-8")
            print(f"OK\t{name}\t{destination / (name + '.md')}\t4\tfast")
            return 0

        with patch.object(ingest, "ingest_file", side_effect=fake_ingest):
            started = time.monotonic()
            code = ingest.ingest_inbox(self.inbox, self.sources, timeout=0.4)
            elapsed = time.monotonic() - started
        self.assertNotEqual(0, code)
        self.assertLess(elapsed, 2.0, "the whole inbox was bounded instead of each file")
        self.assertIn("TIMEOUT\ta_slow", self.out.getvalue())
        self.assertFalse((self.sources / "a_slow.md").exists())
        self.assertTrue((self.sources / "z_fast.md").exists())

    def test_expired_ingest_preserves_valid_source(self):
        (self.inbox / "slot.txt").write_text("replacement", encoding="utf-8")
        (self.sources / "slot.md").write_bytes(b"Original verified source\n" * 200)

        def fake_ingest(src, destination, **kwargs):
            destination = Path(destination)
            (destination / "slot.md").write_text("replacement", encoding="utf-8")
            print(f"OK\tslot\t{destination / 'slot.md'}\t11\treplacement")
            time.sleep(30)
            return 0

        with patch.object(ingest, "ingest_file", side_effect=fake_ingest):
            code = ingest.ingest_inbox(self.inbox, self.sources, timeout=0.35)
        self.assertNotEqual(0, code)
        self.assertEqual(b"Original verified source\n" * 200,
                         (self.sources / "slot.md").read_bytes())

    def test_move_processed_happens_only_after_publication(self):
        (self.inbox / "move.txt").write_text("本文です。" * 1000, encoding="utf-8")
        code = ingest.main([str(self.sources), "--file", str(self.inbox / "move.txt"),
                            "--move-processed", "--timeout", "2"])
        self.assertEqual(0, code)
        self.assertTrue((self.sources / "move.md").exists())
        self.assertFalse((self.inbox / "move.txt").exists())
        self.assertTrue((self.inbox / "_processed" / "move.txt").exists())

    def test_ingest_timeout_is_logged(self):
        (self.inbox / "slow.txt").write_text("slow", encoding="utf-8")

        def fake_ingest(src, destination, **kwargs):
            time.sleep(30)
            return 0

        with patch.object(ingest, "ingest_file", side_effect=fake_ingest):
            code = ingest.main([str(self.sources), "--file", str(self.inbox / "slow.txt"),
                                "--timeout", "0.3"])
        self.assertNotEqual(0, code)
        self.assertIn("TIMEOUT\tslow", self.out.getvalue())
        self.assertFalse(any(p.is_dir() for p in self.sources.iterdir()))
        log = (self.root / "fetch-log.jsonl").read_text(encoding="utf-8").splitlines()
        self.assertEqual("TIMEOUT", json.loads(log[-1])["status"])


if __name__ == "__main__":
    unittest.main()
