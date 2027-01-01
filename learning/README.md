# Learning route: entanglement routing with a delayed demand

The aim is to understand how a small amount of **classical choice information** (a future pairing request) can force a large amount of **quantum storage**, and why two global parity measurements per connected demand component give the exact optimal saving.

- [Start the 30-milestone understanding map](milestones.md).
- [Start with the scientific model](../science/model.md).
- [Explore one early advice bit and one retained qubit](../science/one-bit-advice.md).
- [Compare message length and information for large switches](../science/advice-rates.md).
- [Read the exact memory law](../science/memory-law.md) or [the fidelity frontier](../science/fidelity-frontier.md).

## One educational anchor

John Watrous, *The Theory of Quantum Information*, Cambridge University Press, 2018, ISBN 978-1-107-18056-7. [Author's manuscript and errata](https://cs.uwaterloo.ca/~watrous/TQI/). The author's freely accessible manuscript is for personal use; this repository links to it rather than redistributing it.

The book develops the finite-dimensional state/channel/measurement language used here, the entropy inequalities in the converse, the Weyl operators underlying the constructions, and the distinction between quantum and classical resources in entanglement protocols. It does **not** supply the delayed matching theorem; this project develops the matching geometry, its parity subspaces, the converse and fidelity construction separately. The [advice extension](../science/one-bit-advice.md) also uses W1–W4 to build a permutation Gram matrix, a covariant residual-state measurement and operator-norm upper bounds. It distinguishes average demand fidelity from the original worst-demand fidelity.

### Anchor-to-project bridge

The numbered references W1–W6 below identify **sections**, not chapters the reader must finish before beginning the project.

| Key | Textbook route | Why it matters for this project |
| --- | --- | --- |
| W1 | [Chapter 1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf), §§1.1, 1.2.1, 1.2.3 | Tensor spaces, operator norms, convexity, semidefinite optimization. The fidelity proof packages protocols as positive contractions; the zero-memory frontier becomes a convex optimization. |
| W2 | [Chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf), §§2.1.2–2.1.3, 2.2.1–2.2.2, 2.3 | States, reductions, purifications, operations, measurements and ensembles. These justify conditioning on a hub's classical flag, refining an instrument, and averaging late outcomes. |
| W3 | [Chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf), §§3.1.2, 3.2.1 | Optimal measurement strategies and fidelity. The score here is squared fidelity with an entire pure Bell-product target, not an average over links. |
| W4 | [Chapter 4](https://cs.uwaterloo.ca/~watrous/TQI/TQI.4.pdf), §4.1.2 | The discrete Weyl operators, including qubit Pauli matrices up to phase, and depolarizing by uniform conjugation. The project uses tensor-product Paulis to build a complete measurement from an orbit. |
| W5 | [Chapter 5](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf), §§5.1.1–5.1.2, 5.2.1–5.2.3 | Entropy, its concavity and subadditivity, the Araki–Lieb inequality (via purification), and strong subadditivity (Theorem 5.36). These convert a maximally mixed reduction or conditional-entropy estimate into a memory lower bound. |
| W6 | [Chapter 6](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf), §§6.1.2, 6.3.1 | Separated parties, local operation/classical communication, entanglement as a resource, and Bell-measurement-based teleportation. We adapt these foundations to entanglement delivery between end users. |

### Notation and assumptions you must translate

1. The hub's initial Bell halves are local to the hub; each user owns the other half. Each acquired link is one supplied perfect Bell pair, not a freely queried state-preparation oracle. All hub systems that persist through the demand delay count toward the same coherent dimension.
2. Watrous uses separate register spaces and represents a measurement by effects that sum to identity. Here the hub's *early* instrument has a classical outcome and a bounded quantum output; its *late* measurement can depend on both the outcome and the revealed matching.
3. A pure-state target is a tensor product of Bell states over a requested perfect matching. In this project the symbol for output fidelity is the **square** of the conventional fidelity function of Watrous §3.2.1, so it equals the expectation of a rank-one projector. Every trial is counted.
4. Entropy is in bits. A conditional state of rank at most the retained quantum dimension has entropy no greater than the base-two logarithm of that dimension. The project applies this to the conditional user state, *not* the unconditional mixture over hub flags.
5. Bell pairs have two commuting parity observables on their two qubits. Tensor-product Paulis are developed in W4, but the graph of possible pairing requests, intersecting stabilizer algebras, logical basis changes and alternating-cycle overlap calculation are project-specific bridges.

### From six permutations to many users

For eight users and two retained qubits, leave two pairs unresolved. Count the completions in each family, then divide the number of demands by the number of completions. The answers are 12 messages for permutations and 35 for arbitrary matchings. Use W1 and W2 to see why a common hub state bounds the sum of scores across many requests. Then apply W5 to compare the true law with independent advice and demand. Try erasing half the exact messages. This halves the mutual information while preserving every original label in the alphabet. [Follow the proof](../science/advice-rates.md).

The background phase (M01–M12) builds this language from local state objects to the complete task. The innovation phase (M13–M30) establishes the exact law, the constructive saving and the fidelity frontier, ending with the one-bit tradeoff, the growing-family advice laws, scientific consequences and boundaries. The map is about the project's intrinsic ideas, independent of any reader's current skills.

## How valuable is a partial hint about either of two future matchings?

Replace a perfectly disclosed request on a few trials by a slightly biased guess on every trial. Compare both policies at the same information cost using the conditional early measurement.

[Follow the argument](../science/binary-advice.md) · [Check the example](../verification/check_binary_advice.py)
