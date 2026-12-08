# Tool reference

`<skill_dir>` means the directory containing this skill's SKILL.md; `<survey_dir>`
is the current investigation's directory. Use Python 3.10+.

## Acquisition

```sh
python3 <skill_dir>/scripts/fetch.py <survey_dir>/sources author-year-name https://example.org/article
python3 <skill_dir>/scripts/ingest.py <survey_dir>/sources --file /path/to/saved.html --name author-year-name --url https://example.org/article
```

`fetch.py` validates destinations and content, saves accepted originals/text and
appends acquisition outcomes to `<survey_dir>/fetch-log.jsonl`. Output is tabular
`OK`, `FAIL` or `TIMEOUT`; inspect the status and resulting text, not just the process exit
code. Failed replacement must not destroy an existing valid source.

Acquisition has an enforced **15-second default wall-clock limit per source**.
The budget covers download, retries, alternate-location lookup, conversion and
validation together; individual stages do not receive fresh budgets. Expiry
terminates acquisition subprocesses, records `TIMEOUT` and returns a nonzero
exit. Local ingestion is bounded per file, including each file in an inbox.
Only timely validated results are published; atomic local publication, logging
and process/staging cleanup can add overhead after source processing stops.
The limit applies to these CLI routes, not independently to low-level
`fetch_source` / `ingest_file` calls made by other Python code.

Both commands accept `--timeout SECONDS`, a finite positive duration. For example,
an explicitly chosen longer attempt can use `fetch.py ... --timeout 30`; choose
such an override deliberately within the approved survey budget and record the
reason in `log.md`. Do not automatically increase it after failure or use an
outer tool timeout as a substitute for acquisition cleanup and outcome logging.
For a timed-out source, inspect any retained result and log, then consider a
lawful alternative or report the access limitation rather than retry indefinitely.

HTML is converted with optional `ax` or the standard-library fallback. PDF uses
`pdftotext` or `pdfminer.six`/`pdf2txt.py`; scanned PDF may require `pdftoppm` and
`tesseract` language data. YouTube transcripts use `yt-dlp`, not video downloads.
Set `IMOZURU_OCR_LANG` for OCR languages and `IMOZURU_YT_LANGS` for transcript
languages when needed. Install required optional converters before using them.
Confirm the executable is available to the acquisition process (including its
`PATH`) before retrying conversion. Dependency installation is setup work, not a
reason to suspend the per-source acquisition deadline.

The fetcher can retry transient errors and resolve an exact DOI/PMCID to a lawful
open-access version; `--no-fallback` disables that alternate-location search.
Original/resolved URLs and acquisition route are logged. Do not assume an alternate
version is identical without inspecting it.

On failures, seek lawful author/repository versions, different evidence or other
discovery routes within budget. Report access limits; do not bypass walls.
For public JavaScript-rendered content, a permitted browser must be explicitly
sandboxed (`chromium_sandbox=True` / `chromiumSandbox: true`); never add
`--no-sandbox`. If this is unavailable, ask the User to save content lawfully,
then ingest it. Browser use must not access internal/private destinations either.

`ingest.py` validates local saved HTML/PDF/text, normalizes newlines and logs
`via="user-browser"`. It accepts a file or `--inbox <directory>` with optional
`<name>.meta.json` URL/name metadata. Do not use `--move-processed` unless moving
the User's originals is authorized. `--short-ok` is only for a genuinely short
document confirmed by inspection; it does not disable wall checks.

## Scholarly traversal

```sh
python3 <skill_dir>/scripts/chain.py find "paper title"
python3 <skill_dir>/scripts/chain.py refs W123456789 -n 20 --log <survey_dir> --round 1
python3 <skill_dir>/scripts/chain.py cites 10.1234/example -n 20 --log <survey_dir> --round 2
python3 <skill_dir>/scripts/chain.py author "author name" -n 20 --log <survey_dir> --round 2
```

Uses public OpenAlex; do not register an API key or payment just to run a survey.
Network access/rate limits may change. Verify title/DOI and author identities;
same-name authors and incomplete recent-paper citations can mislead. Zero indexed
citations is not proof of no citations. Check source reference lists and web
search when indexing fails. Chain results guide reading; they do not verify claims.

Use `--round` to label exploration steps and `--log` to append results to
`queries.jsonl`.

## Query provenance

```sh
printf '%s\n' '{"query":"alternative framing","hits":[]}' |
  python3 <skill_dir>/scripts/queries.py add <survey_dir> --round 1 --by researcher
```

Input is a JSON record or array. Each record requires a nonblank `query`, a
`hits` array (empty for zero results), and an integer `round` supplied in the record
or by `--round`. Optional `by` and `method` identify actor and route, defaulting
to `unknown` and `WebSearch`. Each hit has `url`, optional `title`, and optional
`also` alternate URLs. Record-level metadata overrides CLI defaults.

Records are validated before appending, preserving prior entries. This records
results supplied by the researcher; it does not itself execute a search or
validate that a URL was read. Use `log.md` for synthesis/relevance/budget decisions.

## Quotation fidelity

```sh
python3 <skill_dir>/scripts/evidence.py <survey_dir>
```

Reads `evidence.json` against `sources/`, prints a quote count on success and
claim/quote diagnostics on failure. Nonzero exit means the manifest or at least
one quote failed. The command leaves sources and reports unchanged.
See [Artifact conventions](artifacts.md) for schema, normalization, line tolerance,
and the separate semantic/coverage review required for Markdown reporting.

For programmatic line references, use
`Path(file).read_text(encoding="utf-8", errors="replace").split("\n")`, matching
the checker. `str.splitlines()` also splits PDF form feeds and other Unicode
separators, so it can shift references even when the quotation itself is exact.
For an unexpected mismatch, inspect the retained file/version, literal-newline
indices and excerpt before changing the manifest. Correct the builder or citation,
not the source text or checker tolerance; rerun validation after the correction.
