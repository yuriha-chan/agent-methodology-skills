# Attribution

This repository is maintained by Yuriha.

## Exploratory Research

`skills/exploratory-research` incorporates field mapping, source traversal,
acquisition and evidence-checking techniques and tools from
[imozuru](https://github.com/MaryCache/imozuru) by MaryCache.

## Contribution credits

- **MaryCache:** the incorporated imozuru methodology and original tooling
  identified below.
- **Yuriha:** survey-strategy and analysis-dimension methodology; revisions to
  exploration, synthesis and reporting procedures; integration and adaptation of
  the incorporated tooling, including the extracted quotation checker and query
  recorder; subsequent repository-specific changes.

The incorporated imozuru artifacts were taken from revision
`d33a9d8b261293b6051ec74f135f6b726d58b1be`.
Source paths below are relative to its `skills/imozuru/` directory:

- `scripts/fetch.py`, `scripts/ingest.py` and `scripts/chain.py` derive from
  the corresponding acquisition, ingestion and scholarly traversal tools.
- `scripts/evidence.py` adapts quotation matching from `scripts/report.py`.
- `scripts/queries.py` adapts query-record handling from `scripts/digest.py`.

The repository and incorporated artifacts are MIT-licensed. The root
[LICENSE](LICENSE) retains the copyright notices for Yuriha and MaryCache.
A matching license is included in the skill for standalone distribution.
