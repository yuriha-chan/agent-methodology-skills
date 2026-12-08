"""Enforce one wall-clock deadline around a single acquisition worker."""

from __future__ import annotations

import math
import multiprocessing
import os
import signal
import subprocess
import time

DEFAULT_TIMEOUT_SECONDS = 15.0


class TimeoutValueError(ValueError):
    pass


def parse_timeout(value: str) -> float:
    """Return a finite positive number of seconds; there is no disabling value."""
    try:
        seconds = float(str(value).strip())
    except (TypeError, ValueError) as exc:
        raise TimeoutValueError("timeout must be a number of seconds") from exc
    if not math.isfinite(seconds) or seconds <= 0:
        raise TimeoutValueError("timeout must be finite and positive")
    return seconds


class Outcome:
    __slots__ = ("timed_out", "exitcode", "elapsed")

    def __init__(self, timed_out: bool, exitcode: int | None, elapsed: float):
        self.timed_out = timed_out
        self.exitcode = exitcode
        self.elapsed = elapsed


def _context():
    # fork keeps captured fixtures and test doubles visible to the worker on POSIX.
    # Windows has no fork, so spawn is used there.
    methods = multiprocessing.get_all_start_methods()
    return multiprocessing.get_context("fork" if "fork" in methods else "spawn")


def _bootstrap(target, args) -> None:
    if os.name != "nt":
        try:
            os.setsid()
        except OSError:
            pass
    target(*args)


def _terminate(proc: multiprocessing.Process) -> None:
    if os.name == "nt":
        subprocess.run(
            ["taskkill", "/T", "/F", "/PID", str(proc.pid)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    else:
        # The child may not have called setsid yet, so also kill it directly and
        # retry the group after it has been reaped.
        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except (ProcessLookupError, PermissionError):
            pass
        try:
            proc.kill()
        except (ProcessLookupError, PermissionError):
            pass
        proc.join()
        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except (ProcessLookupError, PermissionError):
            pass
    proc.join()


def run_supervised(target, args, timeout: float) -> Outcome:
    """Run target(*args) in a fresh session and stop its whole tree on expiry."""
    if not math.isfinite(timeout) or timeout <= 0:
        raise ValueError("timeout must be finite and positive")
    proc = _context().Process(target=_bootstrap, args=(target, args))
    started = time.monotonic()
    try:
        proc.start()
        proc.join(max(0.0, timeout - (time.monotonic() - started)))
    except BaseException:
        # Cancellation must not detach the worker from its enforcing supervisor.
        if proc.pid is not None:
            _terminate(proc)
        raise
    elapsed = time.monotonic() - started
    if proc.is_alive() or elapsed > timeout:
        _terminate(proc)
        return Outcome(True, None, elapsed)
    if os.name != "nt":
        # A converter can exit while leaving its own child behind. Do not let
        # those descendants survive a completed (even successful) worker.
        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except (ProcessLookupError, PermissionError):
            pass
    return Outcome(False, proc.exitcode, elapsed)
