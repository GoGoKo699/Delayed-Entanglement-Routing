# Delayed Entanglement Routing

**How much coherent memory must a quantum network switch retain when the requested connections are unknown until after the links have been acquired?**

Consider an ideal star network with one Bell link per user. The hub is told a family of possible perfect matchings in advance, but learns the actual demand only later. It may process the hub halves, keep unlimited classical information, and compress its remaining quantum system before this demand arrives. All users must receive their requested Bell pairs in the same trial.

## How much can a helper tell the hub in advance?

For a uniform request on **2t users**, storing half as many qubits as users still costs about half the request entropy in early bits to attain any fixed positive whole-product fidelity. A shorter message can name some pairs and identify a group whose members will all pair among themselves. The hub can compress that group before learning its internal matching.

More generally, let the stored fraction tend to $`\rho\lt1`$. For mean fidelity at least $`F_0\in(0,1]`$, the two ways of charging for advice give different leading costs.

| Advice budget | Minimum cost to leading order |
| --- | --- |
| Fixed message length | $`(1-\rho)t\log_2 t`$ bits |
| Mutual information | $`F_0(1-\rho)t\log_2 t`$ bits |

This applies to both bipartite permutations and all perfect matchings. [The proof and construction](science/advice-rates.md) give the exact alphabet for perfect delivery, the fidelity exponent at positive subcritical rates and the memory threshold without advice. The six-user calculation below addresses a separate finite question.

## Principal results

For $`n`$ users, form the graph containing every edge in any allowed matching. If this graph has $`c`$ connected components, the exact minimum persistent hub memory, in qubits, is

```math
Q_{\min}=n-2c.
```

The law is an equality for arbitrary early hub instruments and late measurements, and arbitrary local unitary corrections at the user qubits. Two possible matchings forming a single alternating cycle already require all but two hub qubits. A fixed known matching, in contrast, requires no persistent hub memory once all links arrive.

The exact law is also online: after a subset of users' links has arrived, subtract two qubits for each entirely acquired demand-graph component. The construction measures two common parity checks per completed component, stores their signs classically, and retains only the associated stabilizer code. This uses the generalized Smolin-state stabilizer structure; the optimality concerns the delayed-demand operational task.

For exactly two possible matchings, write $`q=n-2c`$. For a cap of $`k`$ stored qubits between acquisition and demand, the optimal worst-demand **whole-output squared Bell-product fidelity** is

```math
F^*(k)=\frac{1+2^{-(q-k)/2}}{2},\qquad 0\le k\le q.
```

For $`k\ge q`$ the fidelity is one. The bound includes arbitrary user local unitary corrections, not just fixed Pauli readout. Every trial is included.

For a feasible deficit (at most $`q`$):

| Memory below the exact optimum | Best whole-output fidelity (two demands) |
|---:|---:|
| 0 qubits | 100% |
| 1 qubit | 85.355% |
| 2 qubits | 75% |
| 4 qubits | 62.5% |

For universal demand with every perfect matching permitted, and no coherent hub memory, the optimal fidelity for $`n=2t`$ users is

```math
F^*(0)=\frac{2^t}{\binom{2t}{t}}.
```

Thus free classical flags do not replace the quantum memory needed for flexible simultaneous entanglement delivery. An exact zero-memory minimax optimization also holds for arbitrary matching families.

## One-bit assistance for six users

For the six equally likely A-to-B permutations, give the hub one early helper bit about the future demand, followed by the full demand only after compression. With no retained qubit the exact mean whole-product squared fidelity is 5/8. With one retained qubit, the bit testing whether the third A user is paired to the third B user achieves

```math
F_{\mathrm{ach}}=\frac{5(1+1/\sqrt2)}{12}\approx0.7112944922.
```

This is the exact optimum for binary projective late readouts with Pauli endpoint corrections (arbitrary early compression). For arbitrary late POVMs and individual local unitary corrections, the optimum lies between this value and the upper bound

```math
\frac{2+3\sqrt2/4+\sqrt7/2}{6}\approx0.7305893046.
```

All 32 bit partitions are accounted for; only the nine equivalent tests of a single specified edge remain potentially competitive. The unrestricted quartet optimum is open. See [the construction and finite tradeoff](science/one-bit-advice.md) and [its converse appendix](science/advice-converses.md).

Sister project: [Entanglement Matching Metadata](https://github.com/GoGoKo699/Entanglement-Matching-Metadata). It studies hidden link association and limited classical side information; this extension turns one early bit about a future pairing into a coherent-memory/fidelity tradeoff.

## Read the science

| To inspect | Read |
|---|---|
| Operational model and precise results | [Model](science/model.md) |
| Exact graph law, online acquisition, robust converse | [Memory law](science/memory-law.md) |
| Optimal two-demand fidelity and zero-memory optimization | [Fidelity frontier](science/fidelity-frontier.md) |
| One early helper bit, six-user construction, restricted optimum and unrestricted bounds | [One-bit advice](science/one-bit-advice.md), [converse appendix](science/advice-converses.md) |
| Advice thresholds, fidelity exponent and closed groups | [Uniform demands](science/advice-rates.md) |
| Significance and boundaries | [Scope](science/scope.md) |
| Prior work and attribution | [Related work](science/related-work.md), [bibliography](references/references.bib) |

## Learn the project

Start with the [educational bridge](learning/README.md) and the [30-milestone map](learning/milestones.md). The [LLM reading guide](llms.txt) maps questions to the scientific proofs and reproducible checks.

## Reproduce the finite checks

From the repository root, with Python 3.11+:

```bash
python -m pip install -r verification/requirements.txt
python verification/verify_matching_memory.py
python verification/verify_one_bit_advice.py
python verification/verify_advice_rates.py
python verification/check_navigation.py
```

See [verification](verification/README.md) for expected results and their limitations. The general laws follow from the analytical proofs, not from finite testing.

## Scope

The resource is the dimension of the persistent hub register at the specified cut, not total installed hardware, total entanglement cost, latency, generation rate, or lifetime. All original user-hub links are supplied and counted; no extra interclient quantum links or shared entanglement are furnished. Exact online memory is measured after each acquired subset is processed. The fidelity law uses one-way hub messages and endpoint local unitary corrections, with the entire target matching scored jointly. The advice-assisted result uses an average over a specific uniform six-demand family, not the base worst-demand score. A general positive-memory fidelity frontier for more than two requests, unrestricted approximate endpoint LOCC, noisy hardware and physical routing costs remain separate questions.

## How valuable is a partial hint about either of two future matchings?

For two equally likely Bell matching requests, the entire optimum at fixed hub qubits and a mutual information budget is attained by symmetric binary advice and a biased early measurement.

[Derivation](science/binary-advice.md) · [Worked connection](learning/README.md) · [Finite check](verification/check_binary_advice.py)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
