# Delayed Entanglement Routing

**How much coherent memory must a quantum network switch retain when the requested connections are unknown until after the links have been acquired?**

Consider an ideal star network with one Bell link per user. The hub is told a family of possible perfect matchings in advance, but learns the actual demand only later. It may process the hub halves, keep unlimited classical information, and compress its remaining quantum system before this demand arrives. All users must receive their requested Bell pairs in the same trial.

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

## Read the science

| To inspect | Read |
|---|---|
| Operational model and precise results | [Model](science/model.md) |
| Exact graph law, online acquisition, robust converse | [Memory law](science/memory-law.md) |
| Optimal two-demand fidelity and zero-memory optimization | [Fidelity frontier](science/fidelity-frontier.md) |
| Significance and boundaries | [Scope](science/scope.md) |
| Prior work and attribution | [Related work](science/related-work.md), [bibliography](references/references.bib) |

## Learn the project

Start with the [educational bridge](learning/README.md) and the [30-milestone map](learning/milestones.md). The [LLM reading guide](llms.txt) maps questions to the scientific proofs and reproducible checks.

## Reproduce the finite checks

From the repository root, with Python 3.11+:

```bash
python -m pip install -r verification/requirements.txt
python verification/verify_matching_memory.py
python verification/check_navigation.py
```

See [verification](verification/README.md) for expected results and their limitations. The general laws follow from the analytical proofs, not from finite testing.

## Scope

The resource is the dimension of the persistent hub register at the specified cut, not total installed hardware, total entanglement cost, latency, generation rate, or lifetime. All original user-hub links are supplied and counted; no extra interclient quantum links or shared entanglement are furnished. Exact online memory is measured after each acquired subset is processed. The fidelity law uses one-way hub messages and endpoint local unitary corrections, with the entire target matching scored jointly. A general positive-memory fidelity frontier for more than two requests, unrestricted approximate endpoint LOCC, noisy hardware and physical routing costs remain separate questions.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
