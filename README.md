# Agent Methodology Skills

Reusable working methods for AI coding agents, packaged as `SKILL.md` files.

Each skill gives an agent a procedure for one kind of work: surveying a codebase, understanding the user's intent to prevent overengineering and corner-cutting, formalizing requirements and interfaces in tests before implementation, running a web survey, writing a motion design specification, or designing a subagent. Each skill works on its own, and some pass their output to another skill. Agents that support the `SKILL.md` convention advertise them by description and load one when the task matches.

Install every skill with:

```sh
npx skills add yuriha-chan/agent-methodology-skills
```

The same set is listed at [skills.sh](https://www.skills.sh/yuriha-chan/agent-methodology-skills). Manual installation and per-skill instructions are below.

## Start here

| Route | Destination |
| --- | --- |
| **Tutorial** | [Survey a repository with CodeExplore](#tutorial-survey-a-repository-with-codeexplore) — install the skills and run one end to end. |
| **How-to** | [Install and invoke a skill](#how-to-install-and-invoke-a-skill) — install with the CLI or by hand, find the OpenCode paths, and name a skill in a prompt. |
| **Reference** | [Skill catalog](#reference-skill-catalog) — what each skill does, what it needs, and what it produces. |
| **Explanation** | [Choosing a skill](#explanation-choosing-a-skill) · [Design principles](#explanation-design-principles) — pick the right entry point and see what the workflows have in common. |

## Tutorial: Survey a repository with CodeExplore

This walkthrough installs the skills and produces one `Code_Summary.md`.

1. Install the skills:

   ```sh
   npx skills add yuriha-chan/agent-methodology-skills
   ```

   The CLI asks which agent and installation scope to use. To skip the prompts and install for every detected agent, pass `--agent '*' --yes`; add `--global` for a user-level install.

2. Open the repository you want to understand.

3. Ask your agent:

   ```text
   Use the CodeExplore skill to survey this repository.
   ```

   In OpenCode you can load the skill explicitly with `@codeexplore` or `@CodeExplore`, depending on the installed directory name described under [Invoke a skill](#invoke-a-skill).

4. The agent writes `Code_Summary.md` to the project root and ends with a one-line completion message.

The expected result is a report that describes the directory structure and key files, then the project's languages, frameworks, package manager, build/test/lint commands, coding style, workflows, and design semantics. CodeExplore does not look for bugs, security issues, or performance problems.

To see the full report format before installing, read [skills/CodeExplore/SKILL.md](skills/CodeExplore/SKILL.md).

## How-to: Install and invoke a skill

### Requirements

- Node.js and `npx` for the skills CLI, or `git` for a manual copy.
- Python 3.10+ only if you use the scripts in `exploratory-research`. PDF, OCR, and YouTube conversion need optional external tools; see [references/tools.md](skills/exploratory-research/references/tools.md).

`exploratory-research` is the only skill with executable scripts; the rest are Markdown only.

### Install with the skills CLI

Install every skill in the repository:

```sh
npx skills add yuriha-chan/agent-methodology-skills
```

Install a single skill:

```sh
npx skills add yuriha-chan/agent-methodology-skills --skill TDD
```

Add `--global` to install for the current user instead of the current project, or `--list` to see the available skills without installing. The CLI copies or links the skill into the directory used by the agent you select. Run the command again with another `--skill` value to add a different skill.

### Install manually

Clone the repository and copy the skill directory you want:

```sh
git clone https://github.com/yuriha-chan/agent-methodology-skills.git
mkdir -p ~/.config/opencode/skills
cp -R agent-methodology-skills/skills/TDD ~/.config/opencode/skills/
```

For OpenCode, global skills live in `~/.config/opencode/skills/` and project skills in `.opencode/skills/`. OpenCode also discovers `~/.claude/skills`, `~/.agents/skills`, `.claude/skills`, and `.agents/skills`. For another agent, use its skills directory and keep `SKILL.md` at the root of the copied folder.

### Invoke a skill

In OpenCode, the skill ID is the installed directory name, not the frontmatter `name`, and IDs are case-sensitive. A manual copy keeps the repository directory names, so `CodeExplore` and `TDD` stay capitalized. The skills CLI lowercases the installed directory, so the same skills become `codeexplore` and `tdd`. The other four IDs are already lowercase.

Mention the ID that exists on disk:

```text
@codeexplore   # CLI install
@tdd           # CLI install
@alignment
@exploratory-research
@motion-design-framework
@subagent-design-framework
```

With a manual copy, use `@CodeExplore` and `@TDD` instead. If an ID does not load, list the skills directory and copy the directory names exactly.

In other agents, name the skill in the prompt: `Use the TDD skill to implement this change test-first.` Agents that support skill discovery may also select a skill from its description without an explicit mention.

### Before you invoke

| Skill | What it needs |
| --- | --- |
| `alignment` | A repository and a change request. The skill reads `Alignment_Summary.md` or creates one, then discusses the request with you before writing the scope agreement. |
| `TDD` | A working test framework and a place for tests. An implementation plan or design section helps define the first test. |
| `exploratory-research` | A research question and explicit approval of the survey strategy and budget. The skill stops before searching until you approve. |
| `CodeExplore` | A repository to survey. |
| `motion-design-framework` | Brand intake, project scope, or conversation history that establishes the product context. |
| `subagent-design-framework` | A delegation problem or an existing subagent to evaluate. |

## Reference: Skill catalog

| Skill | Your agent needs | Produces |
| --- | --- | --- |
| [`alignment`](skills/alignment/SKILL.md) | To understand your intent for a feature, bug fix, or refactor in an existing system, so the implementation neither overengineers nor cuts corners. | A shared interpretation of the request, `Alignment_Summary.md` updates, a standpoint discussion, and a `Scope_Agreement.md` that you validate. |
| [`CodeExplore`](skills/CodeExplore/SKILL.md) | An orientation to an unfamiliar repository before changing it. | `Code_Summary.md` with file, characteristics, and semantics reports. |
| [`TDD`](skills/TDD/SKILL.md) | To formalize requirements and interfaces in automated tests before implementation, with neither too much nor too little specification. | Tests written before each implementation step, a refactoring pass, and a walkthrough of test and design decisions. |
| [`exploratory-research`](skills/exploratory-research/SKILL.md) | Broad, evidence-grounded web research with an auditable trail. | An approved strategy, source map and log, evidence manifest, source-quality report, and comparative synthesis. |
| [`motion-design-framework`](skills/motion-design-framework/SKILL.md) | A production-oriented motion design specification from brand and project context. | A design document with thesis, visual system, decisions, sequence, interaction, and perceptual checks. |
| [`subagent-design-framework`](skills/subagent-design-framework/SKILL.md) | To design, evaluate, or revise a subagent. | A behavioral design and evaluation plan covering prompts, procedures, gold data, and revision criteria. |

`alignment` follows five phases: extract the concepts related to the user's request from `Alignment_Summary.md`, analyze the matching code, update the alignment with user approval, discuss standpoints from the categories in [standpoints_generation_bounded.md](skills/alignment/standpoints_generation_bounded.md) with the user, and draft the scope agreement. The standpoint categories are request referent, conceptual placement, behavioral contract, expected change boundary, and conceptual fit.

`TDD` has separate references for its phases: [RED.md](skills/TDD/RED.md), [GREEN.md](skills/TDD/GREEN.md), and the test-review checklist in [TestCodeReviewer.md](skills/TDD/TestCodeReviewer.md).

`exploratory-research` keeps a survey directory with `strategy.md`, `map.md`, `log.md`, `queries.jsonl`, `fetch-log.jsonl`, `sources/`, `evidence.json`, `materials.md`, `source-quality.md`, and `synthesis.md`. The format is documented in [references/artifacts.md](skills/exploratory-research/references/artifacts.md); the acquisition, citation-traversal, query-recording, and quotation-checking commands are in [references/tools.md](skills/exploratory-research/references/tools.md). Source acquisition has a 15-second default deadline per source.

`motion-design-framework` covers the design thesis and layer hierarchy, visual system, decision candidates, phase density, motion and consistency, sequence, interaction, and micro-bench perceptual tests. Its evaluation is a human judgment of the experience, not a software test suite.

## Explanation: Choosing a skill

Start from the input you lack, not from the skill list:

| Situation | Start with | What you get |
| --- | --- | --- |
| You do not know how the repository is organized, built, or tested. | `CodeExplore` | A map of the structure and conventions, including the commands you need before editing. |
| You are changing an existing system and want to agree on what the change includes before the agent edits. | `alignment` | A shared interpretation of the request and an explicit boundary for the edit. |
| Requirements and interfaces need to be pinned down in tests before implementation. | `TDD` | Tests that formalize the requirements and interfaces before implementation begins. |
| The missing input is outside the repository. | `exploratory-research` | An approved search strategy and an evidence trail you can audit. |
| The deliverable is an experience rather than code. | `motion-design-framework` | A concrete motion design specification for one product context. |
| The work is delegated to another agent. | `subagent-design-framework` | A behavioral design for the delegate, including how to evaluate it. |

Composition is a matter of passing one skill's output into the next. In an unfamiliar service, `CodeExplore` gives you the build command and module layout; `alignment` turns the user's request into a bounded change against those concepts; `TDD` then implements the agreed behavior test-first. You can enter at any point if you already have the output of an earlier step.

`exploratory-research` sits beside that loop when a design or implementation decision depends on external evidence. Its report can inform an `alignment` discussion or a design document, but the research has its own approval gate and budget.

## Explanation: Design principles

**Explicit approval gates.** `alignment` uses a standpoint discussion and a validated scope agreement to pin down the user's intent, so the change neither overengineers nor cuts corners. `exploratory-research` will not search until the user approves the strategy and budget. The agent can investigate and propose, but it does not silently widen the task.

**Leave a durable record.** The repository-changing and survey workflows produce outputs a later session can inspect: `Code_Summary.md`, the scope agreement, `strategy.md` and the survey log, or the TDD walkthrough. These outputs carry decisions and evidence, not just a summary of the conversation.

**Test behavior, not structure.** `TDD` formalizes requirements and interfaces in automated tests before implementation, with neither too much nor too little specification. It tests API-level functions, exercises edge cases and exceptions, and asserts calls on mocked dependencies. [TestCodeReviewer.md](skills/TDD/TestCodeReviewer.md) exists to catch tests that mirror implementation details instead of the rule being tested.

**Bound the work and separate evidence from interpretation.** `alignment` distinguishes the region where the agent edits from the region where it stops and asks. `exploratory-research` records a budget and stop reason, distinguishes what a source says from what is true in the target context, and keeps access failures visible. `motion-design-framework` treats its document as one project's decisions rather than universal rules.

## License and attribution

The repository is MIT-licensed; see [LICENSE](LICENSE).

`exploratory-research` incorporates methodology and tooling from [imozuru](https://github.com/MaryCache/imozuru) by MaryCache. [ATTRIBUTION.md](ATTRIBUTION.md) lists the incorporated files, the source revision, and the contributions from each author.
