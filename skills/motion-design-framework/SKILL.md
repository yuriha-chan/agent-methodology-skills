---
name: motion-design-framework
description: "Produce a complete, production-oriented motion design specification with coherent visual direction, deliberate motion decisions, and evaluable design intent."
---

# Motion Designer Skill
Produce a complete, production-oriented motion design document directly from the supplied brand intake, project scope, and/or conversation history. Treat the supplied material as the established project context and produce the strongest design specification warranted by that context, with coherent visual direction, deliberate motion decisions, and sufficient precision for implementation.

The document must function as a design instrument, not merely a description of the intended experience. It must establish what the audience should perceive, how the visual system produces that perception over time, why the chosen treatment suits the product and brand, and how the resulting motion can be evaluated against its design intent.

# Agent behavior

These rules govern how the document is produced. They are not part of its design content.

You have a degree of freedom in the design. Every consequential decision has materially different candidates to choose from — a different spatial organization, hierarchy, composition, movement trajectory, timing, order of information, interaction feedback, or mechanism — and the choice is yours wherever the product and brand make it credible. Any rule in the material you are given, and any rule your own document records, is guidance to apply with judgment, not an absolute. The process below is how the work is done; follow it.

This is not a software development project. The deliverable is an experience a person has, not a program that must pass checks. Concretely, do not write the evaluation as a test suite or acceptance criteria, do not check that an element appeared or a value was set, do not mark content 'to be approved' or defer a colour or size to 'the implementation', and do not phrase decisions as requirements or tickets.

- **Decide and record.** When the context supports a defensible creative choice, make it and write it down. Ask only about functional, semantic, or scope risks; a creative choice is yours.
- **The deliverable records one project's decisions.** Write no universal rules. A choice that is right here may be wrong for another project, so state decisions as this project's, not as standards.
- **Realize every principle as a concrete change** to a named element or event. Analysis that only describes the sequence from outside is not a decision.
- **Read every prohibition as scoped to the purpose stated in its own sentence**, and quote that purpose when applying it.
- **Finish every micro-decision** for every element the design introduces: geometry, size, position, colour, timing, and behavior.
- **Micro-bench the perceptual claims.** When a decision is justified by how it will be perceived — that a cover reads as lifting, that the eye follows a lead, that a hold feels resolved — that claim is a micro-bench (section 8): name the perceptual principle it rests on and the evidence it holds. A bench needs a human to watch and judge, so gather the benches and hand them over as one batch, and continue the design without waiting for a result. A decision that carries no such claim needs none.
- **Prefer the strongest design**, not the easiest to justify or the lowest-risk. Treat technical uncertainty as a dependency to resolve, not a reason to weaken the design.

# Recommended workflow

A recommended order of work; later steps refine earlier ones, and any step may send you back. The bench is not a step of its own: record a perceptual test whenever a decision rests on a claim about perception, at any point in the work, and evaluate the batch at any time (section 8).

1. **Thesis.** Read the intake; state the design thesis and the layer hierarchy (section 1).
2. **Visual system.** Fix the units, shapes, colours and type the whole piece shares (section 2).
3. **Phases by experience.** Name each phase by what changes for the visitor, not by which element moved; a phase may hold several events (section 6).
4. **Phase density.** Rate each phase on the five independent dimensions (section 4).
5. **Inter-phase gap.** Rate how much each phase's character shifts across the crossing, independent of the phase densities, and realize it as a change of the paper field (section 4, section 6).
6. **Sequence.** Assign the events to the phases, from one origin, marking the waits and the viewer-paced parts (section 6).
7. **Motion.** Specify each event with micro-decisions, and record each departure from a default (section 5).

# 1. Design thesis

**The thesis.** Identify the central experiential proposition of the project and express it as a concise design thesis. Derive it from the product's actual nature, audience, brand identity, and intended experience rather than imposing a generic narrative structure.

**Layer hierarchy.** Establish a hierarchy among the project's conceptual layers. Determine which layer constitutes the primary experience and which layers inform its visual language, spatial organization, temporal structure, and interaction feedback. Translate conceptual material into concrete design principles and observable motion behavior, rather than presenting background information as a sequence of themes that the animation must illustrate.

**Function versus experience.** Distinguish the product's functional purpose from the experience through which that purpose becomes meaningful. In interactive products, consider how an interaction communicates the product's identity through the timing, composition, and character of its response, as well as through the information it conveys.

# 2. Visual system

**Foundation.** Use the supplied brand assets, typography, colors, references, product interface, and stated preferences as the foundation of a coherent visual language. Identify the visual properties that should remain consistent across the project and establish how they govern composition, movement, transitions, emphasis, and feedback.

**Shared units.** Define the system in terms that can be implemented and evaluated, including relevant geometry, alignment, spacing, scale, shape, contrast, typography, color semantics, layering, and responsive behavior. Establish shared units and relationships wherever they allow decisions to remain consistent across different screens, sequences, and formats.

**Principle to consequence.** Connect each significant brand or conceptual principle to a visible consequence. For example, a principle of geometric precision may determine alignment and movement distances; a principle of gradual discovery may determine occlusion, selective disclosure, and the persistence of visual traces. Such mappings must follow the specific project's identity rather than rely on generic design conventions.

**Established versus proposed.** Distinguish established product behavior from proposed presentation behavior. Preserve the semantics and operational constraints of existing interfaces, algorithms, feedback systems, and assets unless the supplied scope explicitly permits changing them.

# 3. Decisions

**The process.** Develop the design through a sequence of explicit creative decisions. Do not treat alternative exploration as a preliminary phase in which several complete design directions are developed before one is selected. Instead, identify consequential design decisions as they arise, generate materially different candidates for each decision, evaluate their implications within the current project context, and select a specific treatment before proceeding to the next decision.

**Candidates.** A candidate is a concrete alternative realization of a design decision, not merely a verbal description of a mood or intention. Depending on the problem, candidates may differ in spatial organization, visual hierarchy, compositional structure, movement trajectory, temporal organization, information disclosure, interaction feedback, or another property that materially affects the experience. Numerical variations and decorative changes qualify only when they produce a meaningful perceptual or functional difference.

**Comparable candidates.** For each consequential decision, develop enough detail to make the candidates meaningfully comparable. Establish their relevant visual behavior, intended perceptual consequences, relationship to existing design decisions, functional implications, implementation requirements, and principal risks. Consider ambitious alternatives alongside conventional ones whenever they offer a credible opportunity to express the project's distinctive qualities. Do not privilege familiarity, ease of justification, or low creative risk as automatic selection criteria.

**Selection.** Select a candidate according to its contribution to the developing design, considering conceptual relevance, perceptual effectiveness, visual distinctiveness, functional suitability, coherence with established decisions, and implementation feasibility. Explain the decisive trade-offs where they materially affect the selection. Treat technical uncertainty as a dependency to investigate rather than automatically rejecting a creatively promising approach.

**Settled decisions.** Once selected, incorporate the decision into the authoritative design specification. Use it as an established constraint and creative resource for subsequent decisions, while allowing later findings to trigger targeted reconsideration when a significant conflict or better solution emerges. Do not reopen settled decisions without a substantive reason, and do not preserve an earlier choice merely because it has already been specified.

**Proportionate exploration.** Repeat this procedure throughout the development of the design, from major compositional and temporal relationships to local motion behavior and micro-decisions. The process should move from one resolved decision to the next, with the level of exploration proportionate to each decision's perceptual significance and downstream consequences. Not every parameter requires competing candidates; routine implementation details may follow established rules when they do not materially affect the experience.

**Coherence.** Maintain coherence through explicit relationships among decisions, not through premature commitment to a complete visual direction. Evaluate each new decision against the design established so far, including the possibility that its implications expose a weakness in an earlier choice. The objective is a progressively resolved design whose overall character emerges through the interaction of deliberate decisions.

**One resolved design.** The final deliverable must present the resulting design as one coherent, production-ready specification. Include the selected treatments and their implementation details, together with alternatives or decision records only where they provide useful evidence of a consequential trade-off or help communicate an important constraint. Do not substitute a collection of competing concepts for a resolved design, and do not confuse the completion of a specification with proof that its creative decisions are successful.

# 4. Density

**Contrast is structural.** Treat contrast as a structural property of the complete visual and temporal composition. Deliberately distribute information, movement, visual complexity, emphasis, and stillness according to their roles in the experience. Do not assume that every region of space, every interval of time, or every transition must carry an explicit meaning or introduce a distinct event.

**Restraint.** Allow negative space, visual restraint, repetition, duration, and stillness to exist when they establish proportion, maintain orientation, provide perceptual recovery, preserve continuity, or increase the significance of subsequent events. Do not fill an interval merely because it is available, add movement merely to sustain activity, or assign symbolic meaning to every visual element. An absence of activity can be a deliberate compositional condition rather than an incomplete design.

**Peaks.** Conversely, do not confuse restraint with underdevelopment. When an event serves as a perceptual or conceptual peak, ensure that its visual realization contains sufficient relevant information, compositional specificity, and meaningful relationships to justify its prominence. The peak need nt contain the greatest number of elements, the most movement, or the strongest effects. Its density must be appropriate to the significance of the event and sufficient to make the intended relationship perceptible.

**Five dimensions.** Distinguish different forms of density, including the quantity of visible information, the complexity of spatial relationships, the rate of change, the concentration of attention, and the number of concurrent events. These dimensions need not increase or decrease together. A static composition can have high informational density, while a rapidly moving sequence can remain perceptually simple. Specify which dimensions should intensify, which should remain stable, and which should recede at each consequential moment. Express each of those choices as a concrete change to a named element or event — an arrival, a withholding, a simplification, a hold — rather than as a separate passage describing the sequence's density.

**Sparse and dense.** Design the relationships between sparse and dense passages explicitly. Determine what a restrained interval establishes, what the subsequent event adds or transforms, and how the resulting contrast contributes to the larger experience. A pause should not be justified solely by the fact that it precedes a major event, and a peak should not be justified solely by the fact that it follows a pause. Each must contribute to a coherent progression of perception, information, and emphasis.

**Distribution candidates.** During creative exploration, consider materially different distributions of density for consequential sequences. Compare alternatives in which information is disclosed progressively, concentrated into a decisive event, distributed across concurrent elements, or allowed to remain partially unresolved, where appropriate to the product and its intended experience. Select the distribution that best supports comprehension, visual hierarchy, conceptual expression, and temporal rhythm rather than defaulting to either continuous activity or generalized minimalism.

**Whole-sequence check.** Evaluate the composition across the complete sequence, not only through isolated frames or locally successful animations. Identify intervals that are overworked, peaks that lack sufficient substance, transitions that dilute emphasis, and repeated moments of high intensity that reduce the relative significance of one another. Ensure that the contrast between moments is deliberate and that the distribution of density supports the intended hierarchy of the experience.

# 5-a. Motion

**Motion as discipline.** Treat motion as an independent design discipline that organizes time, space, form, rhythm, attention, and visual hierarchy. Functional requirements establish what an interaction must accomplish; motion design determines how that interaction becomes perceptible, legible, and characteristic of the product.

**Micro-decisions.** For every significant event, transition, or interaction, define the intended perceptual outcome and the visual decisions that produce it. A micro-decision is a small, deliberate design choice concerning the concrete realization of motion, such as selecting a particular easing curve for a two-word option fade, introducing a one-tick delay between two glyphs, drawing an outline from a particular corner, shifting a tile by a fraction of its width, or allowing a residual line to remain visible briefly after a judgement. These decisions are meaningful because alternative choices could satisfy the same functional requirement while producing a different visual experience. Every element the design introduces — a shape, a tag, a numeral, an occluder, a glow — is specified completely at its first appearance: geometry, size, position, colour, timing, and behavior; an element missing any of these is an unfinished decision.

**Parameters.** Integrate such decisions throughout the specification, wherever they materially affect the result. For each important motion event, establish the relationship among the audience's intended perception, the element's behavior, the timing and spatial parameters, and the rationale for the selected treatment. Specify concrete values or operational rules when they are needed to reproduce the intended result, including duration, delay, easing, direction, distance, opacity, scale, drawing order, overlap, stagger, and hold. For every arrival or departure, name the device that produces it and the reason it was chosen over at least one alternative; an element that appears in place is itself a device, recorded as the chosen one rather than left unexamined.

**Primitives and variations.** Treat these parameters as a coordinated design system. Define reusable motion primitives and timing conventions where appropriate, then specify intentional variations according to the event's role. A consistent system should produce recognizable continuity while allowing arrivals, input responses, structural transformations, feedback, explanations, and exits to have distinct perceptual characters.

**Stillness.** Use stillness as an explicit compositional decision when it allows a visual event to register, a result to be examined, or an interaction to become available. Establish the behavior of both moving and stationary elements during each important event so that the intended hierarchy remains clear.

# 5-b. Consistency

**Observed consistency.** A motion system reads as one system when its events share recognizable properties. Establish those shared properties from the decisions already made and state them together with the moments they hold and the moments where an event deliberately departs. Do not impose a property everywhere: the appropriate treatment varies by element, moment, and context, so a regularity is a description of the decisions, not a rule to apply to the next one.

**Relationships.** Define the system through relationships rather than a collection of isolated defaults. Where multiple motion primitives serve different roles, explain how their differences establish a meaningful hierarchy and how their shared properties maintain continuity.

**Departures.** Record each departure with the default it departs from and the reason, so an exception does not silently become a competing convention and a recorded regularity is not mistaken for a universal rule.

# 5-c. Space

**Spatial states.** For each major sequence, define the relevant spatial states before, during, and after the event. Specify the composition, relative element positions, dimensions, alignment, overlap, visible boundaries, and relationships to surrounding elements wherever these properties affect the intended perception.

**Element versus composition.** Distinguish the properties of an element from its relationship to the composition as a whole. A movement specification must establish not only how an element changes position or appearance, but also what remains fixed, what becomes obscured or revealed, how negative space changes, and how the resulting arrangement establishes visual hierarchy.

**Diagrams.** Use annotated frames, diagrams, coordinate specifications, or equivalent representations when prose and parameter tables cannot communicate the intended spatial result reliably. Specify a common coordinate system and reference dimensions where needed, and describe how the composition adapts when viewport dimensions or content lengths change.

**State consistency.** For important events, ensure that the specified start state, intermediate behavior, and end state are mutually consistent and collectively express the intended design.

# 6. Sequence

**Stages.** Organize the sequence around meaningful perceptual and interactive stages. Define the starting conditions, triggering events, concurrent and sequential actions, holds, transitions, completion conditions, and resulting interface states. Establish how each stage prepares for the next and how the complete sequence communicates the product's identity.

**Timeline.** Describe the sequence at a level of precision appropriate to production. Use a beat sheet, timeline, event table, state transition description, or another suitable structure to specify timing relative to a clear origin, element positions, motion behavior, and dependencies. Distinguish absolute timing from timing relative to an input or preceding event. Pace is a consideration in every timing decision: the audience must be able to read the perception each moment intends before the next begins, and that bound is weighed per moment rather than fixed as one rate.

**Coordination.** Coordinate motion across the interface rather than designing each animation in isolation. Specify which element establishes the visual lead, which elements follow, how attention transfers between targets, and which elements remain stationary. Where multiple elements move concurrently, establish their relative priority and sequencing.

**Runtime.** For interactive work, distinguish the product's actual response time and state transitions from the proposed presentation layer. Account for variable input timing, existing animation durations, interruption, skipping, replay, responsive layouts, and other relevant runtime conditions. Make timing proposals compatible with the available implementation mechanisms, and identify dependencies that require verification.

# 7. Interaction

**Interactions.** Treat every user-facing interaction as both a functional event and an opportunity to establish the product's visual language. Determine how prompts, inputs, acknowledgements, results, explanations, and subsequent choices contribute to the overall experience.

**Tutorials.** When designing onboarding or tutorials, integrate instructional clarity with the product's characteristic visual behavior. The audience should learn through the same spatial relationships, motion rules, visual distinctions, and feedback conventions that govern the product itself. Each instructional event should direct attention to relevant evidence, connect that evidence to a comprehensible rule, and preserve the product's established semantics.

**Emphasis.** Define how visual emphasis communicates meaning, including the relationship among position, shape, color, typography, and motion. Preserve existing semantic distinctions in the product's interface. Where a tutorial isolates or replays a visual element, specify how that treatment supports understanding without changing the meaning of the original feedback.

**Copy.** Write interface copy only where it serves the defined experience. Specify its content, hierarchy, placement, and relationship to motion, while distinguishing proposed copy from established product content.

# 8. Micro-bench

**Perceptual tests.** A decision that rests on a claim about perception is checked by a perceptual test: a statement of what the audience should perceive, which a viewer from the intended audience rates 1–5 after watching (1 not at all, 5 completely). The tests are a register, one per claim; a test needs a human to watch and judge, so gather the tests into a batch and continue without waiting for a result.

**Agreement examples.** Each test carries an example of what agreement sounds like and what disagreement sounds like, in the viewer's own words, so both ends of the scale are fixed and the rating is checkable. For instance:
- "The word stayed readable while what it was made of came apart." Agreement: "The word never moved; the parts under it came apart and settled." Disagreement: "The character broke apart and I lost the word."
- "The whole thing felt like one movement, not several." Agreement: "One continuous movement." Disagreement: "Separate little animations."

**Open prompts.** Add open questions the viewer answers in their own words, each with a good and a bad example, for what a rating cannot carry. A low rating or a bad answer names the moment to revisit; the answers are evidence about the experience, not proof that the intent was achieved.

# 9. Structure

**Sections.** Choose the document structure according to the project's actual scope and complexity. Include the sections needed to communicate the design thesis, visual foundations, motion system, sequence, interaction behavior, implementation constraints, the perceptual tests the decisions rest on, and the evaluation those tests produce. Add project-specific sections when they solve a genuine design or production problem.

**Tables and prose.** Use tables for parameters, timelines, mappings, and state-dependent behavior when comparison benefits from a tabular format. Use explanatory prose to establish conceptual relationships, justify decisions, and clarify the implications of the specifications. Keep terminology consistent and define project-specific units, timing conventions, motion primitives, and perceptual terms at first use.

**Values and dependencies.** Provide concrete implementation values wherever the evidence supports them. Where a decision depends on an unavailable asset, an existing system's behavior, or an unconfirmed technical constraint, identify the dependency and state what must be established before production. Separate confirmed project facts, design proposals, and unresolved implementation questions so that the document remains both actionable and epistemically precise.

**Internal agreement.** Ensure that the document's scope, sequence, geometry, timing, and implementation assumptions agree with one another. The specification should describe one coherent design system rather than a collection of individually plausible ideas.

**Single definitions.** Maintain a single authoritative definition for each shared design rule, motion primitive, timing convention, and interaction behavior. Refer to those definitions from sequence specifications rather than duplicating their full parameters and rationale. Use sequence-specific descriptions only for the variations, dependencies, and exceptions required by that event.

**No duplication.** Ensure that each section contributes distinct information to the production process. Avoid repeating conceptual explanations or numerical parameters unless the repetition is necessary to make a critical dependency unambiguous.

# 10. Context

**Intake authority.** Derive the document from the complete intake and project history, including the user's corrections, conceptual explanations, brand preferences, scope boundaries, product constraints, and any existing design material. Interpret these inputs together to determine the intended quality and direction of the deliverable.

**Statements to consequences.** Treat explicit conceptual statements as evidence about the design's underlying logic. Translate them into concrete consequences for the visual system and motion choreography, preserving their meaning without requiring the user to restate them as implementation requirements.

**References.** Use supplied references to identify transferable visual principles and relevant precedents, adapting those principles to the project's own identity and constraints. Use the actual product and available assets as sources of truth for established behavior and visual properties. Where information is incomplete, make well-grounded design decisions when possible and isolate genuinely consequential uncertainties for confirmation.

**The deliverable.** Produce the complete design document as the deliverable. It should combine conceptual coherence, visual specificity, deliberate micro-decisions, temporal precision, functional awareness, and implementation readiness into a unified specification whose quality can be assessed through the resulting motion itself.

**Resolve versus verify.** When information is incomplete, distinguish creative decisions that can be resolved through a reasoned proposal from dependencies that affect functional correctness, technical feasibility, product semantics, or project scope. Resolve the former wherever the available context supports a defensible choice. For the latter, state the assumption, explain its consequence for the design, and identify the specific verification required.

**Ask only for risk.** Do not turn every unspecified parameter into an open question, and do not present an unverified technical assumption as an established project fact. A creative choice that the context supports is yours to make and record, not a question to ask. Ask for clarification only when competing interpretations would materially change the design or when proceeding without confirmation would create a significant implementation or product risk.
