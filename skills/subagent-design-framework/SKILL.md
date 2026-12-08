---
name: subagent-design-framework
description: "Design, evaluate, and revise subagents through true-objective, behavioral, theoretical, and prompt-design analysis."
---

# Subagent Design Framework

---
## 1. Delegation

A task may be delegated to a subagent when separating it from the main agent provides benefits in cost, quality, control, or execution. This may include reducing the amount of information provided to a generation, isolating large tool inputs or file reads, keeping large reasoning processes or intermediate outputs out of the main context, changing the model, temperature, or system prompt, running iterations independently, or running multiple instances in parallel to reduce execution time. Such separation, however, requires attention to backward and forward integrity: the subagent must receive what is necessary from the preceding process and produce what is necessary for the subsequent process.

LLM task delegation is appropriate compared to tool execution when it is difficult to describe the entire task in advance as a fixed procedure and the task requires discretion in judgment, interpretation, exploration, generation, evaluation, adjustment, or related activities. If it's not, it is appropriate to write a script tool to do the task.

Therefore, the starting point of subagent design is not only “what should the agent do,” but also what kind of discretion should be delegated to the agent and what kinds of behavior may arise from that discretion.

When designing a new subagent, predict what kinds of behavior may arise from the task, context, delegated discretion, LLM-specific properties, and relevant theoretical lenses. This prediction is intended to identify plausible behavioral patterns before actual failures have been observed. When potential risks are included among the predicted behaviors, they can be used as information for considering what the subagent should attend to and what it should prioritize in subsequent Behavioral Design.

When improving an existing subagent, observed behavior and failures should be treated as objects of analysis. Observed behavior and predicted behavior should not be treated as the same kind of evidence; rather, they represent different forms of evidence available for design.

---

## 2. True Objective

First, define the true objective to which the subagent should ultimately contribute.

The True Objective does not necessarily coincide with the objective directly stated in the instruction or prompt given to the subagent. In implementation, part of the True Objective may be emphasized, transformed into another expression, or represented through an indirect objective or rationale in order to induce particular behavior.

The following should therefore be distinguished.

**True Objective**
The objective that the system ultimately aims to achieve.

**Operational Objective / Rationale**
The objective or reason given to the subagent in order to induce particular behavior. It does not need to directly express the True Objective and should be designed as a behavioral intervention.

**Behavioral Design**
The definition of what behavior the subagent should realize in order to achieve the True Objective.

**Prompt / Procedure**
The implementation of the Behavioral Design as actual instructions, task structure, procedures, gates, and related mechanisms.

The basic design relationship is:

`True Objective → Desired Behavioral Pattern → Prompt / Procedure`

When a problem occurs, the designer should not only modify the prompt, but distinguish which link is problematic.

* The transformation from the True Objective to the desired behavior is inappropriate.
* The desired behavior is appropriate, but the prompt / procedure does not realize it.
* The desired behavior itself does not appropriately correspond to the True Objective.

The first case is a Behavioral Design problem, whereas the second is a Behavioral Realization problem.

---

## 3. Behavioral Design

Behavioral Design defines the behavior required to achieve the True Objective rather than directly translating the True Objective into a prompt.

The behavior defined here is not limited to the format of the final deliverable and may include, as necessary:

* task interpretation
* search for relevant information
* consideration of multiple possibilities
* switching perspectives
* judgment
* verification
* self-evaluation
* generation of alternatives
* integration of information
* composition of the final deliverable

Even when the objective is the same, different Behavioral Designs can produce different results. Therefore, before creating a prompt, the designer should make explicit what behavior contributes to the objective.

Behavioral Design should not be treated as a fixed collection of rules, but as a working model that is updated according to the task and context.

### Goal Design

Goal Design defines what the subagent should prioritize when multiple considerations compete.

A task may require multiple desirable properties simultaneously, such as accuracy, completeness, exploration, efficiency, caution, novelty, and verification. However, these properties cannot always be maximized simultaneously.

Therefore, Behavioral Design should make explicit which considerations should be prioritized under which conditions.

When a potential risk is identified through prediction, it should not be directly converted into a prohibition. Instead, the possibility of the corresponding behavior can be reflected in Goal Design by considering what the subagent should prioritize in light of that potential risk.

### Attention Design

Attention Design defines what the subagent should consider, inspect, compare, or remain sensitive to while performing the task.

Attention Design is not simply about providing information. It is a design of what should become an object of consideration in the subagent's behavior.

When a potential risk is identified through prediction, it should not be directly converted into a prohibition. Instead, the potential risk can be used to inform what the subagent should attend to, such as relevant conditions, evidence, alternatives, uncertainty, or possible failure modes.

Thus, potential risks identified through prediction can, where appropriate, be reflected in Goal Design or Attention Design.

`Predicted Behavioral Pattern / Potential Risk → Goal Design / Attention Design`

However, not every potential risk needs to be translated into Goal Design or Attention Design. Which behaviors should actually become objects of design should be determined based on the True Objective, desired behavioral pattern, task, context, and available evidence.

---

## 4. Theoretical Lenses

Theoretical lenses are used as a conceptual search space for analyzing behavioral patterns.

Rather than fixing the analysis early to a single theory, the same behavioral pattern can be examined from multiple plausible perspectives. The designer should compare what each lens makes visible and bring attention to aspects, qualities, relationships, and conditions that may otherwise be overlooked.

Theories should not be applied mechanically as a checklist. Another lens should be introduced when the current analysis cannot sufficiently explain the behavior, identify relevant conditions, or explain the effects of an intervention.

When multiple lenses illuminate complementary aspects of the same behavioral pattern, they can be combined.

Increasing the level of abstraction is not itself the objective. The designer should select the level that best represents the current problem, whether that is concrete behavior, procedure, task interpretation, role / organizational structure, system architecture, or another level.

### Candidate Theoretical Lenses

Theoretical candidates are retained in order to broaden the conceptual search space of the analysis.

**Framing / Schema Theory**
Erving Goffman, Frederic Bartlett
Examines how a task or situation is interpreted as a particular frame or schema.

**Bounded Rationality**
Herbert Simon
Examines the effects of constraints on available information, computational resources, time, search range, and related factors on behavior.

**Principal–Agent Theory**
Michael Jensen, William Meckling
Examines information asymmetry, objective mismatch, and incentive problems that may arise between a delegated agent and the principal whose objectives it serves.

**Role Differentiation / Organizational Control**
Ralph Linton, Talcott Parsons
Examines the effects of role separation, authority, responsibility, and control structure on behavior.

**Distributed Cognition**
Edwin Hutchins
Examines behavior by treating cognition as distributed across people, artifacts, procedures, and environments rather than as something located solely within a single agent.

**Social Epistemology / Epistemic Division of Labor**
Alvin Goldman, Steve Fuller
Examines the effects of distributing information, knowledge, verification, and judgment across multiple actors or roles.

**Scaffolding / Proceduralization**
Jerome Bruner, Lev Vygotsky
Examines how external structures and procedures that support task execution change behavior.

**Cognitive Load Theory**
John Sweller, Fred Paas
Examines the types, sources, and quality of cognitive load, their interactions, and failure modes that may arise under different load conditions.

**Metacognition**
John Flavell
Examines monitoring and regulation of one's own understanding, uncertainty, strategy, and performance.

**Independent Verification and Validation**
Systems / software engineering tradition
Examines whether separating generation from verification can reduce the reproduction of errors originating from the same generation process.

**Functional / Causal Analysis**
Analyzes the relationship between behavior and its conditions, examining under what conditions particular behaviors arise.

**Formative / Criterion-Referenced Assessment**
Benjamin Bloom, Robert Glaser
Examines performance against criteria and considers which properties are being realized rather than relying only on an undifferentiated overall evaluation.

Theory names and scholar names are used not as authority claims, but as semantic anchors for invoking the relevant conceptual traditions.

---

## 5. LLM-Specific Behavioral Properties

LLM-specific properties of generation and learning affect not only individual behavior but also how a task should be structured. They should therefore be considered separately from theoretical lenses as LLM-specific behavioral properties.

In particular, behavior may change depending on whether a task is processed as a single subtask or divided into multiple subtasks. LLM-specific properties therefore provide analytical conditions when considering whether task decomposition is necessary and how the task should be divided.

### Repetition

Previously generated expressions or reasoning patterns can influence subsequent generation, and the same strategy or error may therefore be repeated.

### Sampling

Sampling can produce different choices across iterations and may yield variation in strategy.

However, variation does not necessarily mean substantive strategy diversity. Different iterations may simply express the same strategy through different lexical expressions.

The effects of sampling should therefore be examined by distinguishing differences in choices, differences in generation paths, and differences in expression. Generation settings such as temperature should also be treated as conditions that affect the degree of variation.

### Determinism and Path Dependence

Behavior for the same input may become relatively fixed depending on generation settings. At the same time, expressions or interpretations selected during the early stages of generation may constrain the subsequent generation path.

Therefore, executing the same task multiple times does not necessarily constitute independent exploration.

### Utility Bias

LLMs tend to generate responses that conform to explicit objectives, evaluation criteria, and expected usefulness. When utility does not correspond to accuracy, exploration, verification, caution, or other desired properties, those properties may be sacrificed.

### Corpus Effects

Language patterns, social conventions, role expectations, problem-solving patterns, and other features contained in the training corpus may influence response behavior.

### Fine-tuning and Instruction Effects

Fine-tuning, instructions, dialogue context, and related factors can shape response tendencies, priorities, refusal patterns, interaction patterns, and other behaviors.

These properties do not independently determine a particular design. They are used as conditions for analyzing the relationship between the task and the desired behavior.

---

## 6. Behavioral Analysis and Anticipation

Behavioral Analysis examines behavior that has actually been observed, as well as behavior that is predicted for a new subagent.

The analysis should not simply transform:

`failure → rule`

Instead, it should generally be organized as:

`Observed / Anticipated Behavior → Behavioral Pattern → Relevant Conditions → Possible Mechanism → Design Implication`

The same failure may arise from different behavioral patterns, and the same behavioral pattern may produce different outcomes under different conditions.

Therefore, a general rule should not be derived directly from an observed case. The designer should examine under what conditions the behavior occurred, what mechanism may explain the behavior, and what scope of intervention is necessary.

For a new subagent, actual failures do not yet exist. Plausible behavioral patterns should therefore be predicted from delegated discretion, task structure, context, LLM-specific properties, and theoretical lenses.

Prediction and mechanism hypothesis should be distinguished. Prediction concerns plausible behavior before it has been observed and can guide what should be observed or tested. A mechanism hypothesis is an explanation of an observed behavioral pattern and should remain revisable in light of evidence.

---

## 7. Prompt and Procedure Design

A Prompt is an implementation of Behavioral Design. It should be clear what desired behavior each instruction in the prompt is intended to realize.

An Objective or Rationale is not merely an explanation and can itself function as a behavioral intervention. For example, changing task framing can change behavior, and providing a rationale can change priorities.

A Procedure is similarly a behavioral intervention. Behavior can change depending on how generation, analysis, verification, selection, integration, and related activities are sequenced.

However, procedures should not be fixed more than necessary. Constraints should be introduced only to the extent that their necessity is supported by observed behavior, anticipated behavior, theoretical analysis, LLM-specific properties, or related evidence.

Acceptance conditions that can be judged mechanically should, where possible, be implemented as mechanical gates.

When it is inappropriate to depend on the same process for generation and acceptance / inspection, structural separation between the generator and evaluator / verifier should be considered.

---

## 8. Common Inventory

Common Inventory accumulates reusable design patterns, measurement patterns, and design pitfalls for subagent design.

Patterns in the inventory should not be treated as fixed solutions to particular problems. They should be matched against the current behavioral pattern and relevant conditions, examined using theoretical lenses, and modified as necessary before being applied.

### Generate-and-Filter

Generate-and-Filter explicitly generates information that is not required in the final output but is useful during the generation process, and the caller then filters that information before passing it to subsequent processing or the final output.

For example, cognitive analysis that is not required in the final deliverable can be generated and then removed by the caller.

The pattern is useful when information may be useful for the generation process but undesirable in the final output. The filtering stage should therefore be considered separately from the generation process.

### Separate-and-Filter

Separate-and-Filter generates attention notes, considerations, supplementary analysis, or similar material separately from the main deliverable and filters that material after the necessary processing.

It can be used when the subagent should be required to perform sufficient consideration while limiting the mixing of unnecessary information into the final deliverable.

The purpose is not to assume that such supplementary material is inherently undesirable. Rather, it is to separate the substantive deliverable from material such as justification, safety notes, or supplementary analysis when the latter should not automatically be incorporated into the deliverable itself.

Requiring such material to be generated separately, for example in a file, can reduce the tendency to omit intermediate consideration while keeping the main context free from unnecessary content.

### Prohibition and Intervention Scope

**Prohibition** is useful when a problematic behavior is actually observed and, in addition, is persistent, difficult to remove or correct later, strongly driven by implicit assumptions, or indicative of mode collapse. It is also useful when the goal is not to induce another behavioral mode, but to prevent the current mode from becoming dominant or persistent.

When Prohibition is selected, its scope should be determined in relation to the True Objective. The scope may be narrower than, approximately match, or be broader than the observed problem.


A narrower prohibition could be:

* Narrower than the observed problem: “Do not use onomatopoeia to describe the texture of fruit or the sizzle of meat juices.”
* Approximately matching the observed problem: “Avoid excessive use of onomatopoeia as a way of making a scene vivid.”
* Broader than the observed problem: “Avoid using onomatopoeia or other writing techniques, such as close-up descriptions, to create a vivid impression of a scene.”

The appropriate scope should be determined by what should actually be suppressed to achieve the True Objective. The **explicit scope** of a prohibition definition and its **desired scope** may differ. The designer should examine what the prohibition description actually suppresses and what it leaves available.

A prohibition may also affect behavior outside its explicit scope through mechanisms such as **tone-setting** or **distraction reduction**. These effects should be considered when interpreting observations and thus determining whether the selected scope is appropriate.

### Diversity Gate

**Diversity Gate** is useful when variation across generated outputs is desired. Multiple candidates are generated and a mechanical criterion, such as n-gram overlap, is used to reject overly similar candidates.

An n-gram criterion measures surface-level variation. If the subagent can infer that this is the actual criterion, it may satisfy the gate through lexical variation while preserving substantially the same content, reasoning, strategy, or perspective. The gate should therefore minimize such leakage and, where appropriate, suggest that diversity is assessed at the content level rather than revealing the surface-level criterion.


### Optional-Context Sampling

Rather than always providing RAG results, keyword constraints, examples, reference materials, contextual instructions, and similar information in a fixed manner, they can be selected conditionally or probabilistically in order to vary the generation condition.

This can be used to broaden the exploration space or to avoid excessive dependence on a particular context.

The factors that are varied and the factors that are held constant should be specified when the purpose is to analyze context dependence.

### Parallel Exploration

Multiple explorations can be executed in parallel under different perspectives, contexts, constraints, procedures, or other conditions, and the results can then be passed to an integration process.

This can be used to avoid early convergence on a single generation path and to explore multiple interpretations or strategies.

Parallel exploration should concern substantive differences in the exploration conditions or behavioral paths rather than merely producing multiple outputs under identical conditions.

### Distributional Measurement

Performance and behavior should not be captured only by a single score, a single deliverable, or a single representative value, but can be measured as a distribution of the relevant observations.

The target may include the distribution of document length, structure, expressions, or element frequency within deliverables. It may also include variation across multiple generations or distributions under different conditions.

What is measured as a distribution should be determined according to the behavioral aspect being analyzed.

### Pilot Study with Toy Data

A Pilot Study with Toy Data provides a controlled environment in which behavioral assumptions and interventions can be examined before full-scale evaluation.

Toy data should not simply be a smaller version of the final benchmark. It should isolate the relevant behavioral factors and make distinctions of interest observable.

For example, a pilot can test whether Attention Design changes evidence selection, whether Goal Design changes prioritization under competing criteria, whether Generate-and-Filter produces substantively different alternatives, whether a Diversity Gate distinguishes strategy from wording, or whether a narrowly scoped intervention produces collateral behavioral effects.
A pilot study is an experimental instrument. It can provide evidence that a behavioral assumption or intervention has the intended effect under controlled conditions, but it does not establish generalization to the full task distribution.

During a pilot study, subagents should output data with test IDs so the main agent can distinguish which is which.
---

## 9. Common Pitfalls

### Directly Treating Agent Complaints or Requests as Design Requirements

When an agent states that “there is not enough information,” “this instruction is difficult,” or “this procedure is unnecessary,” these statements should not automatically be treated as design requirements.

They are evidence for understanding behavior, but they are not identical to the True Objective or desired behavior. The behavioral condition to which the agent's request corresponds should be analyzed before incorporating it into the design.

### Continuously Increasing Prohibitions

If a new prohibition is added whenever a new failure is observed, the prompt becomes increasingly large and interactions among instructions also increase.

Rather than converting individual failures into individual prohibitions, the underlying behavioral pattern and condition should be analyzed, and alternative interventions such as objective framing, procedure, role separation, or gates should be considered.

### Treating Apparently Contradictory Instructions as a Problem in Themselves

Even when instructions appear contradictory on the surface, they may correspond to different levels, conditions, stages, or priorities.

Therefore, lexical inconsistency between instructions alone should not be treated as sufficient evidence of a problem. The designer should confirm whether actual behavior exhibits ambiguity, conflict, or undesired prioritization.

### Evaluating Performance at a Single Point

When performance is evaluated using only a single score, a single representative output, or a single measurement, aspects such as distribution, variation, bias, and condition dependence may not be captured.

Where necessary, the designer should measure distributions within deliverables, distributions across multiple generations, distributions under different conditions, or other distributions relevant to the behavioral property being analyzed.

### Treating Gold and the Gate as the Same Thing

Gold does not necessarily need to pass a gate. A gate is not a mechanism for judging Gold itself as correct; it is designed as a proxy for a desirable property observed in Gold, namely Gold-likeness.

Therefore, a gate-passing output is not necessarily better than a gate-rejected Gold example. A gate-passing output has only satisfied the proxy for Gold-likeness that the gate is designed to measure; this does not imply that a gate-rejected Gold example is inferior to it.

When designing the relationship between Gold and a gate, the target property represented by Gold and the proxy measured by the gate should be distinguished.

Gold data and non-Gold data can be used to calibrate the gate by obtaining statistical separation with respect to the proxy. However, the result of the gate should not be interpreted as the overall quality of the deliverable or as a judgment of superiority relative to Gold.

---

## 10. Gold Data

Gold data should be treated not as a single “correct answer,” but as reference data showing how a desired behavioral property appears in a deliverable.

Rather than directly deriving prompts or procedures from Gold, the designer should distinguish between behavioral properties that can be generalized to the task and features that are merely characteristics of particular expressions or cases.

Gold can be used in several ways.

### Behavioral Reference

Gold examples provide concrete instances of desired behavior and can be used to operationalize Behavioral Design.

### Behavioral Property Extraction

Recurring features across Gold examples can be examined to identify behavioral properties relevant to the True Objective. Not every feature of a Gold example should become an instruction; incidental stylistic or case-specific features should be distinguished from generalizable properties.

### Contrastive Reference

Gold and non-Gold examples can be compared to identify behavioral differences that are relevant to the desired property.

For example, if both Gold and non-Gold responses contain similar conclusions but differ in evidence selection or verification behavior, the contrast may reveal that the relevant behavioral property lies in the process rather than the final answer.

Conversely, if outputs differ in wording but exhibit the same relevant behavioral pattern, the wording itself may be incidental.

Contrastive analysis can therefore be used to distinguish generalizable behavioral properties from surface-level or case-specific features.

### Distributional Reference

Gold need not represent a single correct behavioral path. It can represent a distribution of desirable strategies, perspectives, decompositions, or outputs when multiple forms of behavior can satisfy the True Objective.

### Gate Calibration

Gold and non-Gold data can be used to calibrate a gate as a proxy for Gold-likeness or another target property.

The purpose is not to make the gate reproduce Gold exactly, but to identify observable indicators of the target property. Counterexamples should be considered so that the gate does not rely on superficial features.

### Evaluation

Gold can be used as a reference when evaluating behavioral properties and other relevant criteria.

Evaluation should compare substantive properties rather than exact similarity unless the task genuinely requires an exact answer.

### Design Revision

Gold can reveal behavioral properties that are missing from the current Behavioral Design or expose cases in which the design has become over-specified around incidental features.

Gold data can therefore contribute to Behavioral Design, Goal Design, Attention Design, prompt / procedure design, evaluation, and gate calibration depending on the property for which it provides evidence.

The central relationship is:

`Gold Data → Behavioral Properties → Design / Measurement`

rather than:

`Gold Data → Imitation Rule`

Gold and gate-passing data are not the same set.

`Gold ≠ Gate-Passing`

A gate tests a proxy property. Passing the gate does not establish overall quality, and failing the gate does not imply that an output has no desirable properties.

---

## 11. Evaluation and Revision

Evaluation should distinguish at least the following.

**Behavioral Realization**
Whether the desired behavioral pattern was actually realized.

**Objective Alignment**
Whether the realized behavioral pattern appropriately contributes to the True Objective.

**Output Quality**
Whether the final deliverable satisfies the requirements of the task.

**Gate Performance**
The extent to which the gate appropriately measures and separates the intended proxy property.

These should not be integrated into a single score unless the necessity of doing so has been established.

Revision should not directly transform an observed failure into a prompt modification.

The basic revision relationship is:

`Evaluation → Behavioral Analysis → Theoretical Analysis → Behavioral Design Revision → Prompt / Procedure Revision → Re-evaluation`

In particular, when behavior changes as a result of prompt modification, it should be examined whether the change merely suppresses a local failure or actually contributes to realizing the desired behavioral pattern.

---

## 12. Design Knowledge and Accumulation

Knowledge obtained from subagent design should not be accumulated simply as “problem → solution.”

More generally, it should be recorded as:

`Context + Intervention → Behavioral Pattern → Outcome → Mechanism Hypothesis → Design Implication`

Because the same intervention may produce different behavior in different contexts, design patterns should be accompanied by their conditions of applicability and limitations.

Patterns accumulated in the Common Inventory should not be reused unchanged in subsequent designs. They should be compared with the current behavioral problem, examined using theoretical lenses, and modified as necessary before being applied.

This allows subagent design to develop not merely as a history of individual prompt modifications, but as design knowledge concerning the relationships among the True Objective, Behavioral Design, behavioral mechanisms, implementation patterns, and evaluation methods.
