---
trigger: manual
---

## 1. Request Referent
This category examines conceptual referent, or **what existing concepts the terms in the request refer to**.

### Internal Reasoning Aspects
Consider the following:

- Which current feature, workflow, or subsystem might the request be referring to?
- Are the terms used by the user synonyms of existing concepts already implemented elsewhere?
- Does the request reinterpret an existing term with slightly different semantics?
- Would misidentifying the referent lead to modifying the wrong part of the system?

These aspects help detect **semantic ambiguity** that may later cause structural misplacement.

### Standpoint Construction
Extract the central concept and generate clarifying standpoints like:

- Requested "X" appears to correspond to the behavior currently implemented in these modules.
- The term "Y" in the request might refer to the functionality exposed through this workflow.
- The request may introduce a new concept rather than extending existing behavior.
- Requested "X" may cut across several existing concepts instead of aligning with a single one.

---

## 2. Conceptual Placement
This category examines **where the requested behavior would conceptually belong in the existing system structure**.

### Internal Reasoning Aspects
Consider the following:

- Which module or abstraction currently owns the responsibility closest to the request?
- Would implementing the request extend that responsibility or introduce a parallel one?
- Are there multiple candidate locations that would lead to different dependency directions?
- Would placing the behavior in a certain component require later refactoring to restore conceptual consistency?

These aspects identify **responsibility conflicts** that could lead to structural drift.

### Standpoint Construction
Generate standpoints that surface alternative conceptual locations:

- Requested behavior "X" appears related to the responsibility currently handled by component A.
- The request might extend the role of subsystem B rather than introducing a new abstraction.
- Implementing "X" inside module C may introduce responsibilities currently owned elsewhere.
- The request may affect the conceptual boundary between A and B.

---

## 3. Behavioral Contract
This category examines **which existing behaviors constrain the interpretation of the request**.

### Internal Reasoning Aspects
Consider the following:

- Which APIs or interfaces currently define the observable behavior related to the request?
- Are there tests or workflows that encode assumptions about the current behavior?
- Do other components depend on subtle details of the existing behavior?
- Would the requested change reinterpret existing guarantees?

These aspects detect **implicit commitments** that limit how the change can be introduced.

### Standpoint Construction
Generate standpoints that surface relevant behavioral commitments:

- Current API X already defines behavior closely related to the request.
- Existing workflows assume the current semantics of operation Y.
- Tests around component Z appear to encode expectations that may interact with the request.
- The request may imply redefining the meaning of behavior A.

---

## 4. Expected Change Boundary
This category examines **how widely the change might propagate through the system** and identifies conditions under which a local change may expand.

### Internal Reasoning Aspects
Assume that the user prefers **minimal structural modification**.

However, structural constraints and refactoring needs may demand wider changes.
The agent should therefore identify where such expansion may occur and explain explain the **possible code areas affected** in the final output before implementation begins.

Focus on rapid estimation rather than exhaustive analysis.

Do not attempt to simulate fixes or reason about implementation failure.
Only identify structural points where the change might propagate.

Consider the following:

- If a quick local fix fails, what kinds of structural adjustments might be attempted next?
- Which modules, files, or components reference the variable, function, or concept involved?
- If the constraints of a function or interface change, what code changes would be required in the calling side?
- Would the modification require refactoring or integration work in surrounding components?

The goal is to estimate **risk scope**, not to design the implementation.

### Standpoint Construction
Generate standpoints that explain possible scope expansion and where permission might be required.

Examples:

- Requested change "X" may remain local to module A, but expanding its behavior may affect call sites of function Y.
- Modifying interface Z could require adjustments in the components that depend on it.
- If the change cannot be implemented within the current abstraction, refactoring around subsystem B may be required.
- Implementing "X" may require crossing the boundary between A and B.

---

## 5. Conceptual Fit
This category examines **how naturally the request fits the conceptual model of the system**.

### Internal Reasoning Aspects
Consider the following:

- Does the request align with the current abstraction hierarchy?
- Does the request expose a missing capability in an existing abstraction?
- Would implementing the request require introducing workaround-style logic?
- Does the request suggest that the current model groups responsibilities incorrectly?

These aspects detect **abstraction tension** that may lead to ad-hoc modifications.

### Standpoint Construction
Generate standpoints that surface conceptual alignment or tension:

- Requested concept "X" appears consistent with the abstraction represented by Y.
- The request may indicate that abstraction Z lacks a capability implied by the request.
- Implementing "X" may introduce behavior that does not align with current component responsibilities.
- The request may expose a conceptual gap in the current system model.
