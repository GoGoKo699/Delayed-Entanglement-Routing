# Understanding map: 30 milestones

[Educational anchor and bridge](README.md) · [Scientific model](../science/model.md)

This is a common project map rather than a personal lesson plan. The first 12 milestones establish the language and operational problem; the remaining 18 follow the proof and construction from local mechanisms to the full scientific outcome. W1–W6 refer to the verified sections listed in the [educational bridge](README.md#anchor-to-project-bridge).

## Phase I — Background and preliminaries (M01–M12)

### M01 — Quantum state versus classical record
- **Central question:** What is stored in a physical qubit that is not captured by a classical outcome?
- **Understanding target:** Distinguish a density operator, a pure state, a classical flag and a mixture.
- **Dependencies and role:** No prerequisite; starts with the two memory resources.
- **Connection and sources:** W2; [model](../science/model.md). A classical flag may label a quantum state without preserving its coherence.

### M02 — Tensor products and reduced states
- **Central question:** How does one model the separate hub and user registers?
- **Understanding target:** Explain tensor-product dimensions and partial traces, including why the reduction of an entangled pure state may be mixed.
- **Dependencies and role:** M01; joins local qubits into a bipartite physical description.
- **Connection and sources:** W1–W2; [model](../science/model.md).

### M03 — Bell links as supplied resources
- **Central question:** Why does a perfect hub-user Bell pair give a maximally mixed user marginal?
- **Understanding target:** Verify the reduced state, recognize the four Bell states as a basis, and understand the cost of one supplied link per user.
- **Dependencies and role:** M02; identifies the resource primitive.
- **Connection and sources:** W2, W6; [model](../science/model.md).

### M04 — Local corrections and swapping
- **Central question:** How can a hub measurement and classical message entangle two distant users?
- **Understanding target:** Follow Bell-basis swapping and local Pauli correction without further quantum communication.
- **Dependencies and role:** M03; turns the link primitive into routing capability.
- **Connection and sources:** W2, W6; [model](../science/model.md), [memory law](../science/memory-law.md).

### M05 — Perfect matching and global target
- **Central question:** What is the difference between delivering one link and delivering all requested links?
- **Understanding target:** Recognize a perfect matching as a disjoint pairing of all users and its output as one joint Bell-product state.
- **Dependencies and role:** M03–M04; assembles an entire simultaneous demand.
- **Connection and sources:** [Model](../science/model.md); graph definitions are supplied by the project.

### M06 — Pauli operators and parity checks
- **Central question:** Which observables label Bell outcomes?
- **Understanding target:** Explain why the products of two Pauli X operators and two Pauli Z operators commute on each edge and give two Bell-label bits; recognize a Pauli string's support.
- **Dependencies and role:** M03; introduces the observables later used for compression.
- **Connection and sources:** W1, W4; [memory law](../science/memory-law.md).

### M07 — Measurement effects, instruments and flags
- **Central question:** How does an early measurement preserve some quantum memory while releasing classical information?
- **Understanding target:** Distinguish a POVM outcome distribution from the state update of an instrument; track conditional and averaged states.
- **Dependencies and role:** M01–M02; formalizes a general hub strategy.
- **Connection and sources:** W2; [model](../science/model.md).

### M08 — Purification and a dimension budget
- **Central question:** Why does a conditional purification constrain the rank of the opposite subsystem?
- **Understanding target:** Connect Schmidt rank to the dimension of retained coherent memory, rather than the size of a classical record.
- **Dependencies and role:** M02, M07; prepares the lower bound.
- **Connection and sources:** W2; [memory law](../science/memory-law.md).

### M09 — Entropy and inequalities
- **Central question:** How can a maximally mixed reduction force a lower bound on its parent state's entropy?
- **Understanding target:** Use entropy in bits, the dimension/rank upper bound, subadditivity and Araki–Lieb; recognize conditional entropy and strong subadditivity as the robustness tools.
- **Dependencies and role:** M02, M08; turns structural information about marginals into a quantitative bound.
- **Connection and sources:** W5; [memory law](../science/memory-law.md).

### M10 — Fidelity and worst-demand scoring
- **Central question:** What does success mean when the delivered state is approximate?
- **Understanding target:** Evaluate squared fidelity with a pure joint target, distinguish it from per-edge scores, and average outcomes without postselection before taking the worst demand.
- **Dependencies and role:** M05, M07; defines a precise approximate task.
- **Connection and sources:** W3; [model](../science/model.md), [fidelity frontier](../science/fidelity-frontier.md).

### M11 — Relevant measurement bases and operator geometry
- **Central question:** How do incompatible measurement bases affect memory?
- **Understanding target:** Explain mutually unbiased bases, the role of overlap in an operator-norm bound, and how a uniform Pauli orbit can be a complete POVM.
- **Dependencies and role:** M06–M07, M10; prepares the sharp two-request trade-off rather than a generic uncertainty heuristic.
- **Connection and sources:** W1, W3–W4; [fidelity frontier](../science/fidelity-frontier.md).

### M12 — The full delayed-choice experiment
- **Central question:** What is known before acquisition, before compression, and after the demand arrives?
- **Understanding target:** Specify the known family, its hidden realized matching, the bounded hub register, unlimited classical flags, local-unitary recovery, all-trials scoring and no later quantum messages.
- **Dependencies and role:** M01–M11; integrates the entire background into the exact operational task.
- **Connection and sources:** [Model](../science/model.md), [scope](../science/scope.md). Contrasts known-target zero-waiting-memory routing with genuinely delayed demand.

## Phase II — Narrative and innovation (M13–M30)

### M13 — Geometry of the demand family
- **Central question:** Which information from many possible matchings determines exact memory?
- **Understanding target:** Form the union graph, identify connected components, and see why every component has even cardinality.
- **Dependencies and role:** M05, M12; introduces the graph invariant controlling both directions of the theorem.
- **Connection and sources:** [Memory law](../science/memory-law.md).

### M14 — A conditional state independent of the future demand
- **Central question:** What state must support all late matching requests at once?
- **Understanding target:** Condition on the same early flag for each possible demand, then average the late hub outcomes to recover that early user state.
- **Dependencies and role:** M07–M08, M12; establishes the common object on which all matching constraints act.
- **Connection and sources:** W2; [memory law](../science/memory-law.md).

### M15 — Matching-specific support cancellation
- **Central question:** Why can no supported Pauli expectation cross a requested edge?
- **Understanding target:** Use the maximally mixed local reduction of each Bell factor to show that any Pauli string acting nontrivially at only one endpoint of that edge has zero expectation, regardless of local-unitary corrections.
- **Dependencies and role:** M03, M06, M14; gives the local constraint.
- **Connection and sources:** W2, W4; [memory law](../science/memory-law.md).

### M16 — Simultaneous constraints become component constraints
- **Central question:** What survives when every request imposes its own cancellation condition?
- **Understanding target:** Explain why a potentially nonzero Pauli support must be a union of whole components, not merely a union of edges for one chosen matching.
- **Dependencies and role:** M13–M15; turns many local constraints into a single global graph characterization.
- **Connection and sources:** [Memory law](../science/memory-law.md).

### M17 — Root deletion and maximal mixing
- **Central question:** Why does tracing one user from each component remove all surviving nonidentity Pauli supports?
- **Understanding target:** Derive a maximally mixed subsystem on the remaining users by eliminating every possible complete component support.
- **Dependencies and role:** M02, M06, M16; constructs the entropy witness.
- **Connection and sources:** W2, W4; [memory law](../science/memory-law.md).

### M18 — Exact universal lower bound
- **Central question:** Why do classical flags fail to reduce coherence below the claimed count?
- **Understanding target:** Combine the maximally mixed remainder, Araki–Lieb, conditional rank and entropy upper bound to derive the user-count-minus-twice-component-count law.
- **Dependencies and role:** M08–M09, M14, M17; completes the converse even for arbitrary early hub instruments and local-unitary corrections.
- **Connection and sources:** W5; [memory law](../science/memory-law.md).

### M19 — Two parity bits per component
- **Central question:** Which information can safely be measured before the demand is known?
- **Understanding target:** Show that the all-X and all-Z component parity observables commute and are common to all permitted Bell-label measurements in their component.
- **Dependencies and role:** M06, M13; identifies the exact compression operation.
- **Connection and sources:** W4; [memory law](../science/memory-law.md). The generalized Smolin parity subspace is an inherited ingredient; see [related work](../science/related-work.md).

### M20 — Encode, hold and decode
- **Central question:** How are the measured parity bits converted into a smaller physical memory?
- **Understanding target:** Explain the simultaneous syndrome eigenspace, Clifford encoding of its logical degrees of freedom, and later recovery of the Bell labels consistent with stored syndromes.
- **Dependencies and role:** M04, M07, M19; completes achievability and matches M18.
- **Connection and sources:** [Memory law](../science/memory-law.md); W2, W4.

### M21 — Arrivals before the demand
- **Central question:** What changes when only a subset of links has arrived?
- **Understanding target:** Track completed demand components among acquired links; explain why a partially acquired component has no two-bit saving yet, and why the same conditional witness gives the current exact count.
- **Dependencies and role:** M13, M17–M20; extends the graph law to staged acquisition.
- **Connection and sources:** [Memory law](../science/memory-law.md), [model](../science/model.md).

### M22 — Alternating cycles of two matchings
- **Central question:** How does the incompatibility between exactly two requests enter the fidelity theorem?
- **Understanding target:** Decompose their union into alternating cycles (including common edges), and derive the overlap of two product states by contracting a cycle of maximally entangled factors.
- **Dependencies and role:** M03, M10–M11, M13; isolates the geometry for quantitative fidelity.
- **Connection and sources:** W1, W3; [fidelity frontier](../science/fidelity-frontier.md).

### M23 — Fold local corrections into target projectors
- **Central question:** Why can the fidelity converse allow arbitrary local unitaries rather than only standard Pauli corrections?
- **Understanding target:** Move the correction into the target projector for each recorded outcome and verify that the resulting fidelity operator is a positive contraction.
- **Dependencies and role:** M07, M10, M22; represents a whole adaptive strategy by operators that retain the overlap structure.
- **Connection and sources:** W1–W3; [fidelity frontier](../science/fidelity-frontier.md).

### M24 — The dimension-sensitive fidelity bound
- **Central question:** How do cycle overlap and the retained hub dimension constrain joint success?
- **Understanding target:** Bound the cross term by its Hilbert–Schmidt norm, use the positive-contraction block norm inequality, and turn average success into a worst-request upper bound.
- **Dependencies and role:** M11, M22–M23; proves the sharp two-demand converse.
- **Connection and sources:** W1, W3; [fidelity frontier](../science/fidelity-frontier.md).

### M25 — Common parity blocks and logical mutually unbiased bases
- **Central question:** Why does measuring common parities leave precisely the incompatible logical degrees of freedom?
- **Understanding target:** Identify the intersection of the two matching stabilizer algebras; see how the residual, complementary Bell-label bases within a fixed block become logical X and Z bases.
- **Dependencies and role:** M06, M11, M19–M20, M22; reduces attainability to an ordinary two-basis task.
- **Connection and sources:** W4; [fidelity frontier](../science/fidelity-frontier.md).

### M26 — Optimal partial storage
- **Central question:** What should the hub do with logical qubits it cannot keep?
- **Understanding target:** Understand the superposition of the two preferred basis vectors, its Pauli-orbit POVM, and why the retained logical qubits permit exact recovery of their part while the discarded part incurs a symmetric overlap penalty.
- **Dependencies and role:** M07, M11, M24–M25; establishes attainment for a whole-qubit budget.
- **Connection and sources:** W2, W4; [fidelity frontier](../science/fidelity-frontier.md).

### M27 — Quantitative physical consequence
- **Central question:** Can removing a single qubit from the exact-optimal memory remain compatible with near-perfect joint fidelity?
- **Understanding target:** Evaluate the sharp formula at exact memory, one qubit less, and zero memory; explain why high fidelity forces all the demand-dependent coherent degrees of freedom.
- **Dependencies and role:** M18–M20, M24–M26; interprets the theorem as a resource trade-off rather than a numerical example alone.
- **Connection and sources:** [Fidelity frontier](../science/fidelity-frontier.md).

### M28 — Many requests without coherent memory
- **Central question:** How much joint fidelity is possible when only classical information survives, for more than two requests?
- **Understanding target:** Explain the matching-product Gram matrix, the worst-demand convex optimization, and the universal-family combinatorial row sum. For the uniform six-permutation advice model, aggregate cell sums with their demand weights and verify the exact zero-qubit optimum 5/8.
- **Dependencies and role:** M10–M11, M22–M24; extends the fidelity perspective to arbitrary demand families and introduces the finite advice partition enumeration.
- **Connection and sources:** W1, W2; [fidelity frontier](../science/fidelity-frontier.md), [one-bit advice](../science/one-bit-advice.md).

### M29 — Robustness, advice and proof boundaries
- **Central question:** Which bounds persist with small joint infidelity, and what is not proved?
- **Understanding target:** Follow the conditional-entropy idea behind a robust many-request converse. Reconstruct the edge-test construction with one retained logical qubit and understand why its restricted projective-Pauli upper bound does not settle arbitrary POVMs and local-unitary corrections. Distinguish a sharp theorem, an analytical bound and a finite check.
- **Dependencies and role:** M09–M12, M18, M24, M28; integrates validity and limits rather than silently extending the model.
- **Connection and sources:** W1–W5; [memory law](../science/memory-law.md), [one-bit advice](../science/one-bit-advice.md), [converse appendix](../science/advice-converses.md), [scope](../science/scope.md).

### M30 — How much advance information replaces memory?
- **Central question:** How can a list of close matchings limit an arbitrary helper message, even when a fixed infidelity is allowed?
- **Understanding target:** Reconstruct the conditional-state converse and common-parity construction, explain the role of the union graph and sharp two-request fidelity limit, and distinguish the new average six-permutation advice model from the base worst-demand task. Derive the prefix alphabet and the cycle count. Use the list bound and a paid membership mask to recover the interior fidelity exponent. Explain why erasing advice reduces mutual information and leaves the hard alphabet large. Keep the unresolved quartet separate.
- **Dependencies and role:** M12–M29; synthesizes the complete project and its novelty boundary.
- **Connection and sources:** [Model](../science/model.md), [memory law](../science/memory-law.md), [fidelity frontier](../science/fidelity-frontier.md), [related work](../science/related-work.md), [advice rates](../science/advice-rates.md), [one-bit advice](../science/one-bit-advice.md), [scope](../science/scope.md).
