# Survey artifacts

Use a survey directory outside the installed skill. Paths below are relative to
that directory.

Apply reporting instructions silently. The report should contain the survey's
content, without announcements about following these instructions.

| Path | Purpose |
|---|---|
| `strategy.md` | Approved objectives, dimensions, query lenses, budget and constraints |
| `map.md` | Vocabulary/people/venues, alternative framings and exploration frontier |
| `log.md` | Tactical decisions, tentative synthesis, checkpoint/budget use and stop reason |
| `queries.jsonl` | Query provenance, including zero-hit searches |
| `fetch-log.jsonl` | Acquisition outcomes and original/resolved URL provenance |
| `sources/` | Local originals and converted source text |
| `evidence.json` | Literal quotations underpinning cited findings |
| `materials.md` | Key sources, relevance and evidence/access status |
| `source-quality.md` | Quality/composition metrics, examples, bias, gaps and refinements |
| `synthesis.md` | Comparative application, unexpected perspectives and implications |

## Analysis dimensions

In `strategy.md`, give each dimension a recognizable label and record:
- The analytical question or comparison axis.
- Its relevance to the survey objective.
- Evidence to seek, including observations that could challenge an initial answer.
- Initial search angles and a heuristic discovery dimension for unforeseen insights.

For example, “Adaptation to contradictory evidence” might ask how research
assistants detect and respond to findings against their initial framing. Seek
documented procedures, observed cases and failures, rather than treating a claim
of “adaptive research” as sufficient evidence.

Use the same labels in evidence notes and `log.md` to connect findings, conflicting
accounts and unanswered questions to the dimensions they inform. A finding may
inform several dimensions or reveal a new one; no separate file or rigid matrix is
required. At checkpoints, record meaningful coverage gaps and how they affect
the next searches. Log dimension changes and their reasons, preserving the
approved objective and budget.

## Mapping and iterative synthesis

For each frontier lead, note its discovery route, relevance, possible perspective
gain and status: unvisited, read, inaccessible, rejected, or pursued. Preserve
rejected/out-of-scope leads with reasons when they explain a gap.

In `log.md`, distinguish tentative interpretations from verified observations.
Record how synthesis and keyword investigation changed the next exploration
choices. Include budget consumption and remaining unexplored routes at checkpoints.

## Key materials

Suggested columns: source/title, original URL, source type, discovery route,
reading/access status, strategic relevance, local file, limitations.

“Discovered”, “downloaded”, “read” and “valid evidence” are different states.
Keep independent-source counts separate from duplicate versions, search hits,
and alternate URLs. Materials may include important inaccessible leads if clearly
marked; do not count them as verified evidence.

## Source quality

State what counts as a valid source and define the denominator before computing
source-type percentages. Use mutually exclusive types or explicitly explain
overlap. Include counts, not percentages alone. If there are no valid sources,
say so and report percentages as not applicable.

Analyze discovery-route and viewpoint concentration as well as source type.
Include actual cited examples of noise, bias or insufficiency; do not invent
representative quotes. Identify missing perspectives, access/conversion failures,
and concrete refined queries. Link quotations to retained text where available.

## Comparative synthesis

Organize around patterns, tensions and unexpected insights, not a link list.
Answer the analysis questions.
Connect patterns across dimensions and include discoveries outside the initial
questions. Note added/reframed dimensions and those left unexplored, with reasons.

Describe what the surveyed material examines and how, incorporating assumptions
and methodological details where needed for accuracy. Weave these details
concisely into the description of the material. Leave interpretation of their
implications and limitations to the reader.

For each material comparison identify:

1. Surveyed claim and source citations.
2. Concrete comparison fact and its provenance (project file:line, User statement,
   observed behavior, or another cited source).
3. Interpretation: alignment, mismatch, gap or uncertainty.
4. Implications and proportionate recommendations/further survey questions.

Describe surveyed claims in context, showing how the source’s point of view and
mode of communication shape their meaning. Distinguish conflicting sources.
A surprising hypothesis can be useful without being confirmed; label it and
propose evidence that could challenge it.

## Evidence manifest

Schema example:

```json
{
  "claims": [
    {
      "claim": "C1: a finding used in synthesis.md",
      "quotes": [
        {
          "file": "author-year-paper.txt",
          "line": 12,
          "end": 14,
          "text": "First literal passage…later literal passage"
        }
      ]
    }
  ]
}
```

Use claim labels such as `C1` in the Markdown alongside original URLs and source
line citations. A quote's `file` is relative to `sources/`, not to the survey root.
`line` is a positive integer; `end` is optional/null or an integer at least `line`.
The checker tolerates two lines on either side, normalizes whitespace and NFC,
and checks ellipsis-separated excerpts in order. Numeric minus signs must remain.

### Line indexing and unexpected mismatches

Line numbers are one-based indices into the retained text read with
`Path(file).read_text(encoding="utf-8", errors="replace").split("\n")`. Python's
text reader normalizes conventional CRLF/CR newlines before this split. A PDF
form feed (`\f`, often a page break) or other Unicode separator does **not** start
a new line for citation indexing. Do not use `str.splitlines()` in a quotation
builder: it treats additional separators as line boundaries and can make exact
quotations appear outside the checker's allowed window.

If verification fails despite apparently matching text:

1. Confirm the manifest points to the retained file and version actually quoted.
2. Inspect the indicated lines using the convention above, including page-break
   characters; compare the builder's indexing with the checker's.
3. Check the excerpt, order of omitted fragments and documented normalization.
4. Correct the citation or builder and rerun the checker. If still unresolved,
   disclose the quote as unverified.

Do not alter retained source text, expand line tolerance or relax matching merely
to obtain a pass. A builder/checker indexing disagreement is not itself evidence
that quotation verification is defective.

`evidence.py` rejects empty manifests and claims without quotes. An evidence-free
survey can still report its failed search, quality limitations and next actions;
do not invent evidence to make a checker pass. State that no verified findings
exist and that quotation validation is not applicable.

Before presenting findings:
- Run the quote checker for nonempty evidence.
- Manually review claim entailment, source context and translation accuracy.
- Check that Markdown claims and quoted quality examples have correct citations,
  and that manifest coverage matches the report. The tool does not parse Markdown.
- Separate unconfirmed leads and hypotheses from verified evidence.
- Summarize verification limits and exploration gaps for User review.
