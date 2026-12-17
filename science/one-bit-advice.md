# One early bit and one retained qubit: six-user permutations

This extension of [the delayed-demand fidelity model](model.md) concerns a uniform, revealed-late permutation, **not** a worst-demand guarantee. The sister project [Entanglement Matching Metadata](https://github.com/GoGoKo699/Entanglement-Matching-Metadata) studies the complementary issue of unlocking usable entanglement when link associations are hidden and classical side information is limited. Here the pairing itself is a future routing instruction; only one bit about it can arrive early.

## Model and results

Acquire six ideal hub-user Bell links, one to each labeled user A1, A2, A3, B1, B2, B3. A uniformly distributed permutation of three elements specifies the three desired edges from Ai to its matched B user. A helper knows the permutation and sends at most one classical bit to the hub before compression. The hub can store unlimited classical flags and at most a two-dimensional quantum register on every early branch. The full permutation is then revealed; the hub makes a demand-dependent late measurement and broadcasts classical correction information. Users apply individual unitaries to their qubits. No extra resources, inter-user quantum operations, or postselection are allowed. Score every trial by squared fidelity to the **entire** three-Bell-pair product and average over the six permutations.

- With no retained qubit, the exact optimum with one bit is 5/8.
- With one qubit, a constructive edge-test bit gives

```math
F_{\mathrm{ach}}=\frac{5(1+1/\sqrt2)}{12}=0.711294492161061\ldots
```

- This is the exact optimum for arbitrary early compression, binary projective late readouts (including a trivial readout), and local Pauli endpoint corrections.
- In the unrestricted one-qubit model (arbitrary late POVMs and local unitary corrections), the following is established:

```math
F_{\mathrm{ach}}\le F^*\le\frac{2+3\sqrt2/4+\sqrt7/2}{6}\approx 0.730589304552019
```

Every advice split except an opposite-parity pair against its balanced-parity complement is strictly inferior to the construction, even in the unrestricted model. These nine edge-test splits are equivalent by relabeling; only improvement within that class is open. An unrestricted exact optimum is **not** established.

## Bell-product geometry and all bit partitions

Write the canonical whole-product vector for permutation $`\pi`$ as

```math
|v_\pi\rangle=\frac{1}{\sqrt8}\sum_{a\in\{0,1\}^3}|a\rangle_A|P_\pi a\rangle_B.
```

The basis permutation moves bit i to position pi(i). Two permutations' alternating-cycle structure gives the overlap of their canonical vectors; the absolute overlap of *any* individually rotated Bell products is bounded by the same value (see [fidelity frontier](fidelity-frontier.md)). In the six-permutation family the resulting matrix has diagonal 1, same-parity off-diagonal 1/4 and opposite-parity off-diagonal 1/2:

```math
G_{\pi\sigma}=2^{c(\pi^{-1}\sigma)-3}.
```

Here $`c`$ counts permutation cycles including fixed points. The parity split follows because distinct permutations of equal parity differ by a three-cycle, whereas opposite parity permutations differ by a transposition. Each opposite-parity pair shares exactly one specified edge, and any given edge occurs in exactly two permutations which differ by a transposition. Thus the nine opposite-parity pairs correspond exactly to edge tests and are equivalent under slot relabeling.

A randomized helper does not improve the optimum: for fixed protocols for each bit, each demand can choose its better bit deterministically. Thus test all 31 nonconstant partitions up to complement plus constant advice (32 total). For an advice cell S use the *sum* of its demand fidelities. The two cell sums are added and divided by six, not averaged with equal cell weights. Conditional on a bit, the early flag distribution is independent of the actual permutation.

For retained dimension D, define a scalar Gram majorant with diagonal 1 and off-diagonal $`\sqrt D\,G_{\pi\sigma}`$. Its largest eigenvalue bounds the cell sum by the positive-contraction Gram argument in [fidelity frontier](fidelity-frontier.md). For parity counts e,o the largest eigenvalue is that of the quotient matrix below (delete rows and columns of absent parity; empty cell value zero):

```math
\begin{pmatrix}
1+(e-1)\sqrt D/4 & \sqrt{eoD}/2\\
\sqrt{eoD}/2 & 1+(o-1)\sqrt D/4
\end{pmatrix}.
```

The two cell bounds give the average after dividing by six. For D=1 the majorant is attained on each cell. Prepare the top eigenstate of the sum of canonical Bell-product projectors, up to a known tensor Pauli, by a Pauli-covariant rank-one hub measurement. Its complete effects sum to identity by uniform Pauli twirling; broadcast the Pauli label to the endpoints. This uses no coherent retention and all outcomes give the same average cell score.

The table shows numerical evaluations rounded to six decimal places.

| Cell parity counts (up to complement and parity swap) | Partitions | D=1 exact optimum | D=2 raw Gram upper | D=2 projective-Pauli upper |
|---|---:|---:|---:|---:|
| (0,0) | 1 | 0.500000 | 0.638071 | 0.569036 |
| (0,1) | 6 | 0.601018 | 0.711896 | 0.656345 |
| (0,2) | 6 | 0.566898 | 0.663644 | 0.626602 |
| (0,3) | 1 | 0.500000 | 0.569036 | 0.569036 |
| (1,1) | 9 | **0.625000** | **0.745812** | **0.711294** |
| (1,2) | 9 | 0.614357 | 0.730760 | 0.684849 |

The raw Gram maximum is $`(2+7\sqrt2/4)/6`$. Grouping two equal-parity pairs in the four-demand cell already improves the global upper to $`(3+\sqrt2)/6\approx0.7357022604`$. The stronger unrestricted exclusion and quartet bounds, and the projective-Pauli upper column, are derived in [the converse appendix](advice-converses.md).

## Constructive edge-test bit

Choose the bit indicating whether the third A user is paired to the third B user, i.e. whether pi(3)=3 (here using one-based user indices).

**Two-demand cell:** If yes, two requests remain. They share one edge and form an alternating four-cycle on the other four users. The [sharp two-demand theorem](fidelity-frontier.md) for one retained qubit gives each request squared fidelity $`(1+1/\sqrt2)/2`$.

**Four-demand cell:** Otherwise the third A user is paired to either the first or second B user. Take logical Pauli generators

```math
X_L=X_{A_3}X_{B_1},\qquad
Z_L=Z_{A_3}Z_{B_2}.
```

They anticommute. Choose a Clifford coordinate map sending them to X and Z on one logical coordinate L, and apply the *conjugate* coordinate map to the hub halves. In these coordinates, canonical target vectors have the form $`|+\rangle_L|w_\pi\rangle`$ for pi(3)=1 and $`|0\rangle_L|w_\pi\rangle`$ for pi(3)=2: the corresponding Bell edge stabilizes the target with eigenvalue +1.

The residual vectors on the other five logical coordinates have Gram diagonal 1, same-mate off-diagonal 1/2, and, across mates, same-parity overlap $`\sqrt2/4`$ and opposite-parity overlap $`\sqrt2/2`$. Divide each physical canonical overlap by the logical-coordinate overlap to obtain these entries. The residual Gram has constant row sum

```math
R=1+\tfrac12+\tfrac{\sqrt2}{4}+\tfrac{\sqrt2}{2}=\tfrac32+\tfrac{3\sqrt2}{4}.
```

Prepare the normalized sum of the four residual target vectors, up to a known Pauli, by a rank-one Pauli-covariant POVM on the five other hub logical qubits. Explicitly, for normalized residual state $`|w\rangle`$, its effects are $`|\overline{P w}\rangle\langle\overline{P w}|/32`$ over the unsigned tensor-Pauli orbit P. The complex conjugate is taken in the encoded computational basis, so remote steering gives the desired Pauli-labeled state. Retain the half of the logical Bell pair on L; no other coherent systems persist. After the demand is revealed, measure X or Z on L according to the mate. The combined known Pauli correction (the early orbit label and the late sign) conjugates through the inverse Clifford to a tensor product of physical single-qubit Paulis. The endpoint Clifford is a coordinate description, **not** a physical collective endpoint operation. The whole-product squared fidelity is R/4 for each of these four requests.

The average over six requests is therefore

```math
\frac{2(1+1/\sqrt2)/2+R}{6}=\frac{5(1+1/\sqrt2)}{12}.
```

This protocol supplies the restricted optimum with no extra persistent entanglement; temporary operations before and after the cut are allowed under the stated resource charge.

## Interpretation

The side information selects a family before the hub discards coherence. With a single retained qubit, its readout basis can carry one of two incompatible parity questions. The edge test allocates the retained coordinate to the remaining alternative mates, improving on the exact zero-qubit score by about 0.0862945. That is a fidelity improvement, not an experimentally measured throughput or latency improvement.

The unrestricted upper is an all-trial converse, not a numerical search result. [Finite verification](../verification/README.md) checks canonical Gram overlaps, all bit partitions, the explicit residual Gram and the numerical margins in the analytical converses. It is not a global optimization certificate for arbitrary qubit POVMs.
