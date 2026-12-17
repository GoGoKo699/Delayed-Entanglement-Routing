# The demand-graph memory law

This account concerns a one-use, delayed-demand quantum network switch. Its resource is the coherent storage needed **between** acquiring links and learning which clients should be connected. It distinguishes this storage from the total number of physical Bell links and from the transient workspace of an implementation.

## Model and exact statement

Let $`V=\{1,\ldots,n\}`$, where $`n`$ is even, and let $`\mathcal M`$ be a known, nonempty finite family of perfect matchings of $`V`$. Each successfully acquired link supplies an ideal Bell pair

```math
|\Phi\rangle_{H_i C_i}=\frac{|00\rangle+|11\rangle}{\sqrt 2}
```

between the central hub $`H`$ and client $`i`$. Different links are initially independent. Each client has a single remote data qubit. The hub may process any acquired halves with arbitrary instruments, retain unlimited classical outcomes, and discard quantum systems. At a storage cut, its remaining joint coherent system has dimension at most $`D`$ in every branch, including any retained ancillary quantum register. The matching $`M\in\mathcal M`$ is revealed only later. New links, if needed, are supplied as fresh independent Bell pairs. The hub can perform an arbitrary final instrument and transmit classical outcomes to the clients, which apply local unitary corrections. There are no extra shared entangled resources, quantum communication or access to discarded hub systems. Every trial is included.

The objective is the joint target

```math
|B_M\rangle=\bigotimes_{\{i,j\}\in M}|\Phi\rangle_{C_i C_j}.
```

We use squared fidelity to this pure target, $`F_M=\langle B_M|\rho_M^{\rm out}|B_M\rangle`$, after averaging over all outcomes and applying their corrections. Error means $`\max_{M\in\mathcal M}(1-F_M)`$. A separate success flag or a favorable marginal fidelity does not replace this joint, all-trials criterion.

Form the **demand graph** $`G=(V,\bigcup_{M\in\mathcal M}M)`$; its connected components are sets of clients that can be linked by chains of allowed demand edges. Every component is even, since each perfect matching pairs all of its vertices internally. For any subset $`A\subseteq V`$ of links already acquired and processed before the demand reveal, let $`c_A`$ count the connected components of $`G`$ contained entirely in $`A`$. In particular, $`c_V=c(G)`$.

**Theorem 1 (exact memory at a storage cut).** If all allowed demands must be achieved exactly and deterministically, then the minimum persistent hub memory after acquisition of $`A`$ is

```math
\boxed{\log_2 D_{\min}(A)=|A|-2c_A.}
```

This minimum can be attained online without revisiting released hub qubits. For $`A=V`$ it is the delayed-demand law $`n-2c(G)`$. For a single prescribed matching, $`c_A`$ simply counts completed pairs, so only acquired halves awaiting an absent partner must remain coherent. At the opposite extreme, a connected demand graph admits a two-qubit reduction after all links arrive, and no further exact reduction.

## Converse: why complete demand components matter

Fix a storage cut and a classical transcript $`f`$. We may refine the hub's early instrument into individual Kraus outcomes, so that the conditional joint state $`|\psi_f\rangle_{Q C_A}`$ of the retained memory $`Q`$ and the acquired remote clients is pure. This can be done even if the instrument originally discards quantum information: a Kraus refinement is a mathematical ensemble description and any subsequent operations are allowed to ignore the added labels. The same overall performance is recovered. If the protocol is exact, every refined outcome of positive probability is exact for every allowed demand, apart from a set of zero probability. The demand family is finite. For arbitrary measurable outcome spaces in finite-dimensional systems, the same reasoning uses conditional density operators and the Kraus refinement of the conditional completely positive map; the sums below become expectations over the outcomes.

Write $`\rho_{A,f}=\operatorname{Tr}_Q|\psi_f\rangle\langle\psi_f|`$. Its entropy, in bits, obeys

```math
S(\rho_{A,f})\le\log_2 D.
```

Fix a possible matching $`M`$. At the end of the protocol, before the announced local unitary corrections, each fine-grained output must be a tensor product of maximally entangled pure two-client states on the edges of $`M`$. A unitary on each single client cannot change this structure, since after those unitaries the output is exactly $`|B_M\rangle`$. The average of the reductions of these pre-correction states to $`C_A`$ equals $`\rho_{A,f}`$, since any future operation by the hub on its own systems, including later independent links, cannot change the existing clients' unconditioned marginal. This observation holds separately for every $`M`$.

Consider any Pauli string on $`A`$ and extend it by identities to all of $`V`$. Let $`T_P\subseteq A`$ be its support. If an edge of $`M`$ has one endpoint in $`T_P`$ and the other outside, the expectation of that Pauli string on every maximally entangled product state for $`M`$ vanishes: the one-endpoint reduction of a maximally entangled pair is $`I/2`$, and the corresponding nonidentity Pauli is traceless. Averaging over the final outcomes preserves the zero. Consequently, a nonzero coefficient of $`\rho_{A,f}`$ in the Pauli expansion can occur only if its support is a union of whole edges of **every** matching in $`\mathcal M`$. Equivalently, the support must be a union of whole connected components of $`G`$ contained in $`A`$.

Select one root from each of the $`c_A`$ completed components, and call this root set $`R`$. Put $`T=A\setminus R`$. No nonempty subset of $`T`$ can be a union of whole completed components, and all incomplete components have at least one vertex outside $`A`$. Thus the only Pauli term in the reduction to $`T`$ is the identity:

```math
\rho_{T,f}=\frac{I_T}{2^{|T|}},\qquad S(T)_f=|A|-c_A.
```

The Araki–Lieb inequality, followed by the ordinary bound on the $`c_A`$-qubit root register, gives

```math
\begin{aligned}
\log_2 D&\ge S(A)_f\\
&\ge S(T)_f-S(R)_f\\
&\ge |A|-c_A-c_A.
\end{aligned}
```

This is a dimension bound on each positive-probability branch of an exact protocol, not merely a bound on its average number of qubits. It uses no Clifford or stabilizer restriction on the hub instrument, and the clients' final unitaries need not be Paulis.

## Attainment: two checks per completed component

For each completed component $`K\subseteq A`$, measure the two hub Pauli observables

```math
X_K=\bigotimes_{i\in K}X_i,\qquad Z_K=\bigotimes_{i\in K}Z_i.
```

Since $`|K|`$ is even, $`X_K`$ and $`Z_K`$ commute. Observables on distinct components commute and all $`2c_A`$ generators are independent. Keep every syndrome sign as a classical flag. The joint conditional hub support is a stabilizer eigenspace of dimension $`2^{|A|-2c_A}`$. A Clifford change of coordinates maps its fixed stabilizer generators to single-qubit signed $`Z`$ operators; the corresponding $`2c_A`$ qubits are now fixed states and can be released. Retain the remaining qubits and the classical syndrome and Clifford-frame information. A product of Pauli checks can be measured by a parity circuit using transient ancillas, and its frame can be computed by binary symplectic elimination.

There is also a direct linear-size compression circuit without separate parity ancillas. For a component of even size $`m`$, choose distinct pivots $`p,q\in K`$. First apply $`\operatorname{CNOT}_{i\to q}`$ for every $`i\in K\setminus\{q\}`$; the conjugated operators are $`Z_q`$ and the product of $`X`$ on $`K\setminus\{q\}`$, respectively. Then apply $`\operatorname{CNOT}_{p\to i}`$ for every $`i\in K\setminus\{p,q\}`$ to map that $`X`$ product to $`X_p`$. Finally apply $`H_p`$, mapping it to $`Z_p`$. The transformed checks are now the two individual $`Z`$ measurements on $`p,q`$. Measure them, record their outcomes, and discard those qubits. This uses exactly $`2m-3`$ CNOTs and one Hadamard before the two measurements; the inverse circuit restores the corresponding coordinates from two fresh known basis states when needed. For a component of size two this reduces to ordinary Bell-basis measurement.

After all links arrive and the demand $`M`$ is revealed, reconstruct the conditional hub state in the original physical coordinates using fresh qubits initialized to the stored syndrome values and the inverse Clifford. Each completed-component check is a product of requested pair Bell checks:

```math
X_K=\prod_{\{i,j\}\in M:\,i,j\in K}X_iX_j,
\qquad
Z_K=\prod_{\{i,j\}\in M:\,i,j\in K}Z_iZ_j.
```

It is therefore compatible with the later measurement of the Bell basis on all requested hub pairs. The outcome is a full Bell label consistent with the recorded signs. The original Bell links implement the usual entanglement-swapping identity: the hub's Bell-product outcome prepares the conjugate Bell product at the clients, which here is the same real Bell basis state. Sending the label lets each pair be corrected to $`|\Phi\rangle`$ by local Paulis. This is an exact, deterministic protocol, including all early and late outcomes.

The normalized identity on the common $`+1`$ eigenspace of the two global checks is locally equivalent to the familiar generalized Smolin state. Its simultaneous decomposition across all pair partitions is inherited, not a claim to a new state. The new operational role is to use its conditional purification as *retained switch memory*, with the converse above proving when the two released qubits per component are optimal.

The direct compression of all currently completed components uses $`O(|A|)`$ elementary Clifford interactions at the hub with suitable connectivity. The more general narrowing-family frame updates may have additional compilation cost. The proof counts persistent storage only; it does not bound routing overhead on restricted hardware, guarantee a low transient peak, remove the $`n`$ physical links, or eliminate the final Bell measurements or their classical messages.

## Simultaneous online attainment when arrivals or the demand family change

The same construction attains the bound at successive storage cuts, not just in separate protocols for each $`A`$. Let the acquired set grow, $`A_{s+1}\supseteq A_s`$. Optionally allow external information to narrow the possible demands from a known nonempty family $`\mathcal M_s`$ to a nonempty subset $`\mathcal M_{s+1}`$ before the actual choice is announced. At each cut the protocol must remain exact for every demand still possible. The narrowing is a restriction of the prior family, not permission to discard unfavorable quantum outcomes.

Maintain a stabilizer frame representing the current eigenspace. Each old completed component breaks into a partition of new completed components under narrowing, since deleting allowed edges cannot join different old components and cannot move a vertex outside the acquired set. In particular, its old global $`X`$ and $`Z`$ generators are products of the new component checks. A component that was incomplete may become complete after arrivals or splitting. Give any newly arriving halves their physical coordinates and preserve the stored Clifford frame on the old halves.

In the updated stabilizer group, the old generators remain valid and their signs are already known; choose an independent basis extending those already fixed. The new generators commute with the old ones and with one another. In the current Clifford coordinates, any such new generator acts as a logical Pauli on the still-retained qubits times a product of known fixed-coordinate $`Z`$ signs. Hence it can be measured on the retained memory (and new arrivals) without access to previously released physical qubits. Update the frame, record its signs and release the newly fixed coordinates. This reduces the persistent memory to exactly

```math
|A_{s+1}|-2c_{A_{s+1}}(G_{s+1})
```

at the next cut. The dimension converse for each current family and acquired subset shows that no exact online strategy can do better there. This statement assumes the still-possible family is known at the cut and every one of its demands must be realizable from that same cut; it is not a claim about arbitrary family expansion or memory minimization with additional probabilistic information about the true request. Transient storage during the change of frame is distinct from the persistent storage after processing.

## Approximate lower bound for arbitrary demand families

Exact memory can be substantially more restrictive than approximate memory. The following bound uses the same demand graph and applies to arbitrary local-unitary corrections, arbitrary hub instruments and every ideal-link arrival set. Let

```math
f(e)=h_2(e)+e\log_2 3,
```

where $`h_2`$ is binary entropy. Suppose the target squared global fidelity is at least $`1-\epsilon`$ for every demand, averaging over *all* early and late flags. For $`0\le\epsilon\le 3/4`$, any protocol has

```math
\boxed{\log_2D\ge |A|-2c_A-(|A|-c_A)f(\epsilon).}
```

This lower bound is used together with the trivial $`\log_2D\ge0`$. Positive-memory sharpness for a general family is not asserted here; the two-demand case admits a sharper exact frontier in the companion account.

**Proof.** Choose one spanning tree of each component of $`G`$. In a completed component choose a root and omit it from $`T`$; in an incomplete component choose a root **outside** $`A`$. Thus $`|T|=|A|-c_A`$. Order the vertices of $`T`$ so that a child appears before any parent also in $`T`$. For every $`i\in T`$, its parent $`j`$ is not among the earlier vertices $`E_i`$ in this ordering. The edge $`ij`$ belongs to at least one allowed matching, which we call $`M_i`$.

For each $`i`$, evaluate the future protocol for matching $`M_i`$. Use the same early conditional pure state as in the exact proof; then let $`y`$ denote the later outcomes. On each pre-correction remote state $`\rho^{f,y}`$, weak monotonicity (the consequence of strong subadditivity $`S(i|E_i)+S(i|j)\ge0`$ for disjoint registers) gives

```math
S(i|E_i)_{f,y}\ge -S(i|j)_{f,y}.
```

The early marginal on $`iE_i`$ is the posterior average over the later outcomes, by no-signalling. Concavity of conditional entropy then yields

```math
S(i|E_i)_f\ge\mathbb E[y\mid f,M_i]S(i|E_i)_{f,y}
\ge -\mathbb E[y\mid f,M_i]S(i|j)_{f,y}.
```

Here it is crucial to apply weak monotonicity to the **post-hub-outcome** state and only then average. Applying it directly to the early averaged pair could give the wrong sign for the desired bound.

Let $`e_{f,y}`$ be the infidelity of the corrected pair $`ij`$ to $`|\Phi\rangle`$. The pair conditional entropy is invariant under the local unitary corrections. Bilateral twirling of the corrected pair yields an isotropic two-qubit state with eigenvalue $`1-e_{f,y}`$ on $`|\Phi\rangle`$ and eigenvalue $`e_{f,y}/3`$ on each orthogonal Bell state. Its one-qubit marginal is $`I/2`$. Conditional entropy cannot decrease under this mixture of local unitaries by concavity, so the original pair obeys

```math
S(i|j)_{f,y}\le f(e_{f,y})-1.
```

The mean pair infidelity is bounded by the mean **global** infidelity for the matching, because the projector onto a pair target tensored with identity on the other clients dominates the global target projector. Therefore $`\mathbb E_{f,y}e_{f,y}\le\epsilon`$. Jensen's inequality for the concave function $`f`$, which is increasing up to $`3/4`$, implies

```math
\mathbb E_f S(i|E_i)_f\ge 1-f(\epsilon).
```

Different $`i`$ may use different demand choices, but all these estimates refer to the same early conditional marginals. Summing the entropy chain rule over $`T`$ gives $`\mathbb E_f S(T)_f\ge (|A|-c_A)[1-f(\epsilon)]`$. Araki–Lieb and $`S(A)_f\le\log_2 D`$, exactly as before, prove the bound. For larger $`\epsilon`$ the same Jensen argument uses the maximum $`f(3/4)=2`$, which provides no useful improvement over nonnegative memory.

In a connected graph with all links acquired and with small fixed $`\epsilon`$, the robust converse gives $`n-2-(n-1)f(\epsilon)`$ coherent qubits. As $`\epsilon\to0`$, it recovers the exact bound. This result concerns storage at one cut and the all-trials global fidelity; it is not a noisy-device threshold theorem.

## Scope note: an exact extension to finite-round endpoint LOCC

The exact converse also survives a limited extension of the endpoint model. Suppose that after the early storage cut the clients and hub may interleave arbitrary finite-round local operations and classical communication, instead of only a hub measurement followed by local unitaries. This extension is stated only for $`A=V`$: each client starts with its one acquired qubit and local product ancillas, and no extra interclient entanglement or quantum communication is subsequently supplied. Every trial must give the exact Bell-product target.

Fine-grain all operations into pure conditional branches. Across the cut separating any individual client from everyone else, its Schmidt rank starts at most two and cannot increase under a product Kraus operation. Its pure-state cut entropy is therefore at most one bit. At the end of every branch, the exact Bell pair across that client's cut has one bit, and its pure data state factors from leftover systems; any additional entanglement in the leftover systems would exceed the rank bound. Average entanglement cannot increase under local operations and classical communication, so at each intermediate branch of nonzero probability the entropy across every individual client cut must already be exactly one bit.

When a client applies a Kraus operator, the reduced state on its current two-dimensional Schmidt support is maximally mixed. Preservation of one bit in each ensuing branch forces the restricted Kraus operator to have its two nonzero singular values equal. It is thus a scalar multiple of an isometry on that support; the scalar gives an outcome probability determined by the support and the chosen local operation, not by the undisturbed correlations with other parties. The clients' accumulated support isometries and classical actions can be tracked by a simulated transcript at the hub. Replace each endpoint outcome with a classical sample of its known probability, defer the corresponding isometry, and carry out the same conditioned hub operations. This changes neither the branch weights nor the hub actions. At the end, each deferred isometry simply embeds the original input qubit into the exact output data qubit with a fixed local junk state: the one-bit cut and pure Bell target leave no entangled environment or nontrivial unused Schmidt support. Restricted to the logical input and output qubits it is a local unitary. Hence this finite-round exact LOCC strategy has an equivalent hub-instrument realization of the type used in the converse, with the same persistent hub size.

This extension relies on exact determinism and the one-qubit local cut. It does **not** establish the approximate fidelity bounds for unrestricted adaptive endpoint LOCC, for which other clients' measurements could alter pair marginals. The approximate statements in this project use the stipulated local-unitary correction model.

## Related sources

- R. Augusiak and P. Horodecki, [Generalised Smolin states and their properties](https://arxiv.org/abs/quant-ph/0411142). The even-qubit state and its pairwise-unlocking structure underlie the attaining stabilizer eigenspaces.
- [Multipartite unlockable bound entanglement in the stabilizer formalism](https://arxiv.org/abs/quant-ph/0703033). The stabilizer description makes the simultaneous pair-partition property explicit.
- L. Hu et al., [Entanglement Distribution in Quantum Switch Networks: Memory Limits and Achievability](https://arxiv.org/abs/2610.28596). Minimum persistent hub memory for a specified target graph with staggered link arrivals; that specified-target problem differs from keeping all members of an unrevealed matching family feasible.
- J. Miguel-Ramiro, M. F. Mor-Ruiz and W. Dür, [Universal nested quantum switch](https://doi.org/10.1038/s41534-026-01317-9). Network pairwise universality and distributed versus central architecture resources; here the input is instead the given star links and the optimized resource is coherent hub storage after their processing.
