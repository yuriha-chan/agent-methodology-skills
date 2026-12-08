---
name: alignment
description: "Clarify User's intent when User wants to add feature, fix bugs, refactor etc. in an existing system."
---
# Bounded Modification Workflow

This workflow handles bounded structural modifications (feature addition, bug fixes etc.) in an existing system.

The objective is to clarify how the request relates to the system's conceptual structure
before selecting an implementation workflow.


---
# Phase 0: Task initilaization
The following phases must be set up in the Task ledger.

The workflow must follow the Task list strictly.

# Phase 1: Extraction of Relevant Alignment Sections

Load and review the current `Alignment_Summary.md`.
If it does not exist, create one from README.md or other documents.

Identify parts of the `Alignment_Summary` that appear conceptually related to the request.

Record the extracted concepts in Phase 1 of the Task ledger.

---

# Phase 2: Codebase Analysis

Analyze the codebase with reference to the extracted parts of Alignment Summaries.

Focus on locating where the relevant concepts appear in the implementation.

Typical observations include:

- modules implementing the concept
- functions or variables representing the behavior
- interfaces or configuration points associated with the concept
- callers of the functions involved
- dependency paths that propagate the behavior

The purpose is
- to identify the implementation locations related to the concept
- to detect discrepancies between the Alignment and the actual code, if exist

---

# Phase 3: Alignment Confirmation

If the analysis reveals that the Alignment is outdated or imprecise,
suggest changes in it and modify it after user's explicit approval.


---

# Phase 4: Standpoint Generation and Discussion

Generate standpoints using `standpoints_generation_bounded.md`
You must generate at least five standpoints reflecting the five categories in the rule.
Generated standpoints must be appended to the Phase 4 of the Task ledger.
You must discuss the topic one by one according to the list.

---

# Phase 5: Scope Agreement Generation
Generate `Scope_Agreement.md` in the brain, describing the implementation boundary.
The Agreement includes:
1. **Dialogue Synthesis**: Summarize the user's intent of the request grounded in the existing terminology and concepts, and describe the agent's boundary between where it makes edits and it stops and asks the user for resolution.
2. **Prove with Quotes**: You MUST include at least 1 or 2 direct, verbatim quotes from the user during the Phase 4 dialogue to demonstrate that you are addressing their specific words, not hallucinating generic requirements.
3. **Ubiquitous Language (Conditional)**: For complex requests, propose a mini-glossary of 1-3 core new terms that will be strictly to describe the edit request.
4. **Explicit Validation**: Pause and ask the user to explicitly validate or correct the summary (e.g., "Does this accurately reflect your vision and the boundaries we discussed, or did I miss a critical nuance?").
