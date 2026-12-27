# Model, question and statements

## Resource and timing

Let the vertex set consist of an even number $`n`$ of labeled users. Each user has one remote qubit and shares one ideal Bell pair with a central hub. The hub can act jointly on all hub halves acquired so far; one Bell link per user is the supplied entanglement budget. Links are independent, and no additional inter-user quantum resource is furnished. Users keep their qubits until a matching is requested. Every persistent quantum degree of freedom at the hub, including any retained ancilla, counts in the dimension cap. Unlimited classical flags are permitted.

The hub knows in advance a nonempty finite set of allowed perfect matchings $`\mathcal M`$. A matching contains disjoint pairs and covers every user. The actual request is supplied only after the storage cut (or, in the online model, after all links arrive). Before the request the hub may apply an arbitrary quantum instrument, retaining a quantum system of dimension at most $`D`$ in every classical branch. Refining Kraus outcomes into additional classical flags is allowed. After the request the hub can measure its remaining register, with fresh local ancillas allowed, and broadcast classical outcomes. Users apply individual qubit unitaries depending on those classical messages and the requested matching.

For a matching $`M`$ the desired output is

```math
|B_M\rangle=\bigotimes_{\{i,j\}\in M}
\frac{|00\rangle_{ij}+|11\rangle_{ij}}{\sqrt2}.
```

Every round is scored. Given output density operator $`\omega_M`$ averaged over all flag and hub-outcome branches after correction, use the squared fidelity with this pure target,

```math
F_M=\langle B_M|\omega_M|B_M\rangle,\qquad
F_{\min}=\min_{M\in\mathcal M}F_M.
```

The criterion is a whole-matching fidelity rather than the mean of individual edge fidelities. No heralded postselection is permitted. The exact delivery case has $`F_{\min}=1`$. A memory of $`k`$ qubits has dimension $`D=2^k`$; the hard cap is branchwise.

## Graph of possible requests

Let $`G`$ be the graph on users consisting of the union of the edges appearing in any allowed matching. Every component has even size, because every matching covers its vertices internally. Let $`c`$ be the number of these components. For partially arrived links $`A`$, let $`c_A`$ be the number of components wholly contained in $`A`$. Graph components are properties of the known family of possible requests, not of an unknown random target.

## Statements and proof routes

- [Exact graph law](memory-law.md): minimum exact persistent hub qubits after processing arrivals $`A`$ is $`|A|-2c_A`$. In particular all-arrived memory is $`n-2c`$. A stabilizer measurement construction attains it, and the support/entropy converse permits any hub instrument and endpoint local unitaries. In the online model future independent links are not accessed prematurely.
- [Robust many-demand converse](memory-law.md): when worst-request fidelity is at least $`1-\epsilon`$, for $`0\le\epsilon\le3/4`$, the persistent logarithmic dimension obeys

```math
\log_2 D\ge |A|-2c_A-(|A|-c_A)
\bigl[h_2(\epsilon)+\epsilon\log_2 3\bigr],
```

where $`h_2`$ is binary entropy. The bound is one-way local-unitary recovery; it need not be sharp.

- [Sharp two-demand frontier](fidelity-frontier.md): for two matchings and $`q=n-2c`$, the best worst-demand squared global fidelity for integer $`0\le k\le q`$ is

```math
F^*(k)=\frac{1+2^{-(q-k)/2}}{2}.
```

This is exact in the local-unitary model. The corresponding arbitrary integer-dimension upper bound is $`F^*\le(1+\sqrt{D/2^q})/2`$, also capped by one; general non-power-of-two attainment is not asserted.

- [Zero-memory frontier](fidelity-frontier.md): for arbitrary request families the exact value is a minimax optimization of the Gram matrix of canonical Bell-product targets. For universal demand on $`n=2t`$ users this simplifies to $`2^t/\binom{2t}{t}`$.

- [One-bit advice frontier for six users](one-bit-advice.md): a separate uniform permutation average-demand model with an early helper bit. With no retained qubit its exact optimum is 5/8. With one qubit the construction is exact for binary projective late readouts and Pauli endpoint corrections, and arbitrary POVMs/individual unitaries obey an improved converse with a remaining optimality gap. This result is not a new worst-demand formula.

## Advice for larger demand families

[Advice rates](advice-rates.md) permits a single early message for a uniform permutation or uniform perfect matching. It compares fixed alphabet size and mutual information at the same hard quantum dimension. The size of the family grows with the number of users. Free hub-generated records contain no advance information beyond the helper message and shared seed.

## Constructive implementation

For an even component of size $`m`$, let $`X_C`$ and $`Z_C`$ be the products of the corresponding one-qubit Paulis on all hub halves in the component. Each matching's Bell measurement has two commuting pair-parity checks per edge; their component products are exactly the two common checks. The hub can measure these checks without resolving a demand. It releases two quantum dimensions in qubit units by storing the two classical signs.

The [direct Clifford circuit](memory-law.md#attainment-two-checks-per-completed-component) uses exactly $`2m-3`$ CNOTs and one Hadamard on the $`m`$ hub halves before measuring two qubits. It stores their two signs and retains only the other $`m-2`$ qubits. After the demand, append two basis-state ancillas bearing the signs, invert the Clifford encoding and Bell-measure the requested edges. Fresh transient qubits and gates are necessary after reveal but do not cross the persistent cut. No spatial gate-neighbor constraint is imposed; the circuit does not establish an advantage in end-to-end physical runtime.

For two possible matchings at a lower memory cap, the constructive frontier instead uses logical mutually unbiased bases and a covariant measurement on the released logical coordinates. The proofs distinguish this more general POVM from the exact Clifford protocol.

Return to [README](../README.md) or continue to the [memory law](memory-law.md) and [fidelity frontier](fidelity-frontier.md).
