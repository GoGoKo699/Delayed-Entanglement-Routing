# Fidelity with limited coherent memory

The exact memory law is a statement about perfect state delivery. Here we ask what is possible when fewer coherent qubits are retained. Fidelity means the expectation of the **joint** projector onto the requested product of Bell pairs, after the clients have applied their outcome-dependent local unitary corrections. It is the squared fidelity with that pure target, not an average of the individual pair fidelities or a fidelity conditioned on success.

Assume $`n=2t`$ acquired ideal star links, one endpoint qubit per user, a known nonempty family of perfect matchings, and no extra supplied entanglement or quantum communication after acquisition. The hub may keep an arbitrary classical record and a quantum system of dimension at most $`D`$ through the demand-reveal interval. All early and late measurement outcomes count. In the formulas with $`k`$ retained qubits, $`D=2^k`$. Neither approximation nor the lower bounds in this chapter cover arbitrary nonunitary endpoint operations.

## Two demands: sharp frontier

Let $`M`$ and $`N`$ be two allowed matchings. Their union decomposes into $`c=c(M,N)`$ alternating even cycles, including a common edge treated as a two-edge cycle. Set

```math
r_0=n-2c,\qquad L=2^{r_0}.
```

**Theorem.** The optimal worst-demand squared joint fidelity with $`k`$ persistent qubits, for integer $`k\ge 0`$, is

```math
F^*(k)=
\begin{cases}
\dfrac{1+2^{-(r_0-k)/2}}{2},&0\le k\le r_0,\\[4pt]
1,&k\ge r_0.
\end{cases}
```

For an arbitrary integer retained dimension $`D`$ (not necessarily a power of two), the upper bound is

```math
F^*\le \min\left\{1,\frac{1+\sqrt{D/L}}2\right\}.
```

The construction below attains the first formula, not an asserted equality for all non-power-of-two dimensions. In particular, for distinct matchings and a deficit of even one qubit, the fidelity is at most $`(1+1/\sqrt{2})/2\approx0.853553`$. This is a whole-output guarantee with arbitrary local unitary corrections, including non-Pauli ones.

### Converse: overlap of arbitrary Bell products

Call a pure state a *matching product* for $`M`$ if it is a tensor product of maximally entangled two-qubit states on the edges of $`M`$. Arbitrary local unitaries applied to the canonical Bell target produce states in this set. If $`\phi_M`$ and $`\phi_N`$ are any matching products for the respective demands, then

```math
|\langle\phi_M|\phi_N\rangle|\le 2^{c-t}=L^{-1/2}.
```

To see this, orient the edges along each alternating cycle of length $`2\ell`$. The coefficient matrix of a normalized maximally entangled pair in this orientation is $`2^{-1/2}U`$ for some $`2\times2`$ unitary $`U`$. With cycle vertices labelled consecutively, arrange the first matching on edges $`(1,2),(3,4),\ldots`$ and the second on $`(2,3),(4,5),\ldots,(2\ell,1)`$. The contraction in the inner product of their tensor products is

```math
2^{-\ell}\operatorname{Tr}(\overline U_1 V_1\cdots\overline U_\ell V_\ell),
```

where the bar is entrywise conjugation and the $`U_i,V_i`$ include any transposes associated with the chosen edge orientation. All factors are unitary, so the trace has modulus at most $`2`$. A common edge also satisfies the same bound with $`\ell=1`$. Distinct components have disjoint vertices and their contractions multiply; summing the half-lengths gives $`\sum\ell=t`$, proving the assertion. Taking every edge state to be the canonical $`\lvert\Phi^+\rangle`$ gives equality, with positive real overlap.

Now fix an early classical flag $`f`$ of nonzero probability. Write $`\rho`$ for the conditional joint state of the client register $`R`$ and retained hub register $`H`$; let $`d_H\le D`$ be the dimension of $`H`$ in this branch. No purity or stabilizer assumption is imposed on $`\rho`$. For request $`M`$, any late hub instrument, including fresh ancillary systems later discarded by the hub, induces a POVM $`\{E_{M,y}\}_y`$ on $`H`$. If the clients apply local unitary $`U_{M,y}`$ upon receiving outcome $`y`$, undo it on the desired Bell-product target $`\lvert v_M\rangle`$ to define

```math
|\phi_{M,y}\rangle=U_{M,y}^{\dagger}|v_M\rangle.
```

These are arbitrary matching products for $`M`$. The conditional all-outcomes fidelity can be written as $`\operatorname{Tr}(\rho W_M)`$, where

```math
W_M=\sum_y|\phi_{M,y}\rangle\langle\phi_{M,y}|\otimes E_{M,y}.
```

This follows directly from the Born rule, without normalizing by the late-outcome probability. Because the effects sum to $`I_H`$, $`0\le W_M\le I_{RH}`$. The pair overlap bound and positivity of the trace of a product of positive operators give

```math
\begin{aligned}
\operatorname{Tr}(W_M W_N)
&=\sum_{y,z}|\langle\phi_{M,y}|\phi_{N,z}\rangle|^2
\operatorname{Tr}(E_{M,y}E_{N,z})\\
&\le L^{-1}\operatorname{Tr}(I_H^2)\\
&=d_H/L\le D/L.
\end{aligned}
```

For positive contractions $`A,B`$, consider the operator row $`[\sqrt A\ \sqrt B]`$. The squared norm of this row is the norm of the block Gram operator

```math
\begin{pmatrix}A&\sqrt A\sqrt B\\ \sqrt B\sqrt A&B\end{pmatrix}.
```

Bounding the diagonal blocks by the identity and the off-diagonal block by its norm gives

```math
\|A+B\|\le 1+\|\sqrt A\sqrt B\|.
```

Use this with $`A=W_M`$, $`B=W_N`$ and bound the off-diagonal operator norm by its Hilbert–Schmidt norm:

```math
\|W_M+W_N\|\le 1+\sqrt{\operatorname{Tr}(W_M W_N)}
\le 1+\sqrt{D/L}.
```

The average of the two fidelities is therefore at most $`(1+\sqrt{D/L})/2`$ in every early flag branch; their worst-demand fidelity is no larger than their average after averaging over flags. The early flag distribution is the same for both demands because the demand has not yet been supplied. This proves the upper bound, including arbitrary adaptive processing between acquisition and delivery, with no restriction to Bell-diagonal measurements. For continuous outcomes, the POVM integrals replace the sums: in finite dimension the matrix-valued POVM has a positive density with respect to its trace measure, and the same nonnegative trace inequality integrates. Bounds uniform in the early flag can likewise be integrated.

### Attainment: shared parity checks and a two-basis logical measurement

Use the Bell-label measurement for a matching: one jointly measurable $`X_iX_j`$ and $`Z_iZ_j`$ check for every edge $`(i,j)`$. In each of the two matching stabilizer groups, the binary Pauli components are constant across each edge. Their intersection is precisely the Pauli group modulo phases generated by the two component-wide checks

```math
X_C=\bigotimes_{i\in C}X_i,\qquad
Z_C=\bigotimes_{i\in C}Z_i
```

for all $`c`$ components $`C`$. This follows because a Pauli assignment constant on both sets of edges is constant along every alternating cycle. The two checks of each component commute, as the component size is even, and the $`2c`$ generators are independent.

The hub first measures these common checks and records their eigenvalues. Each joint eigenspace has dimension $`L`$, corresponding to $`r_0`$ logical qubits after Clifford encoding. Both complete Bell-label bases restrict to orthonormal bases of this same code sector, and the restriction contains $`L`$ Bell-label states for each matching. They are mutually unbiased. Indeed, expanding the relevant stabilizer rank-one projectors in their signed Pauli sums, the only contributing terms in the trace of the product are the $`4^c`$ common elements on which the sector signs agree. The squared overlap is $`2^{-n}4^c=1/L`$. Equivalently, modulo the common stabilizers, the two remaining commuting Pauli subspaces are transverse Lagrangian subspaces of a $`2r_0`$-dimensional binary symplectic space. Their cross-pairing is nondegenerate; choosing dual bases gives a Clifford change of logical coordinates sending one Bell-label basis to the logical $`Z`$ basis and the other to the logical $`X`$ basis, up to phases and relabellings. This is a label change, not an additional oracle or an assumption on the endpoints.

The supplied star links are a maximally entangled state between the full client and hub registers. Conditional on a common-check syndrome, this is a maximally entangled state between the selected hub code space and its complex-conjugate client code space. Applying the chosen decoding Clifford on the hub makes its logical register maximally entangled with a corresponding logical client register. Measuring a logical basis vector on the hub steers the client side to its conjugate vector, which is the appropriate physical product of Bell states. The two logical basis conventions can be made real ($`X`$ and $`Z`$); the client code identification includes any conjugation from the Clifford. Access to logical client gates is not needed.

Retain any $`k\le r_0`$ logical qubits and let $`r=r_0-k`$ be the number to be measured immediately. With $`s=2^{-r/2}`$, define the real unit vector

```math
|\psi_r\rangle=\frac{|0^r\rangle+|+^r\rangle}{\sqrt{2+2s}}.
```

For binary strings $`a,b`$ of length $`r`$, write $`P_{a,b}=X^aZ^b`$. Measure the early POVM

```math
E_{a,b}=2^{-r}P_{a,b}|\psi_r^*\rangle\langle\psi_r^*|P_{a,b}^{\dagger}.
```

It is normalized: averaging over the $`4^r`$ Pauli operators sends a trace-one state to $`I/2^r`$. Record $`(a,b)`$ classically and discard the measured $`r`$ qubits. Since the original logical Bell pairs factorize between the two groups, this measurement does not affect the maximally entangled state for the retained $`k`$ logical qubits. The conditional client state for the discarded logical group is $`P_{a,b}|\psi_r\rangle`$, up to an irrelevant phase.

After the demand is revealed, measure the retained $`k`$ logical qubits in the corresponding basis to obtain their exact labels. If the requested logical basis is $`Z`$, choose discarded-group target label $`a`$. If it is $`X`$, choose the label $`b`$ corresponding to $`Z^b|+^r\rangle`$. In either case the squared overlap of the chosen discarded-group target vector with the steered state is

```math
|\langle 0^r|\psi_r\rangle|^2
=|\langle +^r|\psi_r\rangle|^2
=\frac{1+s}{2}.
```

The full logical basis label, together with the common-check signs, identifies an ordinary physical Bell product of the requested matching. The hub sends the required Bell labels; the users apply local Pauli corrections taking that product to the canonical target. The squared global fidelity is unchanged by those corrections. All outcomes and both demands attain the same value, proving the matching lower bound. For $`r=0`$ the early POVM is trivial and delivery is exact. This construction uses only the $`k`$ persistent qubits and classical flags; it does not minimize early transient ancilla dimensions, temporary gate counts, or classical message length.

## More than two demands

Let $`\mathcal M`$ be a finite nonempty family. For a pair $`M,N\in\mathcal M`$, write

```math
G_{MN}=2^{c(M,N)-t},\qquad L_{MN}=G_{MN}^{-2}.
```

The alternating-cycle count is pair-specific even when the full union graph has fewer components. A useful finite-memory upper bound follows from the same conditional fidelity operators. For any demand prior $`p`$ on $`\mathcal M`$, the weighted sum is the row-operator Gram norm for the blocks $`\sqrt{p_M}\sqrt{W_M}`$. Its diagonal blocks have norms at most $`p_M`$; the off-diagonal blocks have norms at most $`\sqrt{p_Mp_N}\min\{1,\sqrt D\,G_{MN}\}`$. Define the symmetric nonnegative matrix

```math
B(p,D)_{MN}=\sqrt{p_Mp_N}\min\{1,\sqrt D\,G_{MN}\}.
```

The norm of the block Gram operator is bounded by $`\lambda_{\max}(B(p,D))`$: in its quadratic form, replace each vector block by its norm and use the corresponding block norm entrywise. Hence

```math
F^*\le \min\left\{1,\inf_p\lambda_{\max}(B(p,D))\right\}.
```

This is an upper bound, not an asserted exact frontier when $`D>1`$ and there are more than two distinct requests.

### Zero retained qubits: exact optimization

For $`D=1`$, the previous upper bound has a particularly simple matching construction. Let

```math
|v_M\rangle=\bigotimes_{(i,j)\in M}|\Phi^+\rangle_{ij}.
```

Their ordinary Gram matrix is exactly the real nonnegative matrix $`G`$ above, by the alternating-cycle contraction with each pair coefficient matrix proportional to the identity. Thus $`G`$ is positive semidefinite. The zero-memory optimum is

```math
\boxed{\begin{aligned}F^*(0)&=\max_{\sigma\succeq0,\ \operatorname{Tr}\sigma=1}\min_{M\in\mathcal M}\langle v_M|\sigma|v_M\rangle\\ 
&=\min_{p\in\Delta(\mathcal M)}\lambda_{\max}\!\left(\operatorname{diag}(\sqrt p)G\operatorname{diag}(\sqrt p)\right).\end{aligned}}
```

The first expression is a semidefinite program: maximize a real scalar $`f`$ subject to $`\sigma\succeq0`$, $`\operatorname{Tr}\sigma=1`$, and $`\langle v_M|\sigma|v_M\rangle\ge f`$ for every $`M`$. The density operator can be taken on the span of the $`v_M`$: projection onto that span and renormalization cannot lower any of these scores. The second expression results from finite-dimensional minimax, since the minimum over demands equals the minimum over their priors. For fixed $`p`$, maximizing over the density operator gives the largest eigenvalue of $`\sum_M p_M |v_M\rangle\langle v_M|`$. Its nonzero eigenvalues equal those of the weighted Gram matrix. The norm bound already proved gives this same value as an upper bound over every physically allowed zero-memory protocol, including arbitrary local unitary corrections.

For attainability of the entire optimization, not merely of an average at one prior, choose any optimizer $`\sigma`$ of the semidefinite program. On the full $`n`$-qubit hub register make the POVM

```math
E_P=2^{-n}P\sigma^{T}P^{\dagger},
```

where $`P`$ ranges over the $`4^n`$ Pauli-product labels and $`T`$ is transpose in the computational basis. The effects sum to the identity by the Pauli twirl. The steered endpoint state at label $`P`$ is $`P^*\sigma P^T`$. Each client can undo its single-qubit Pauli factor, yielding $`\sigma`$ on every trial. This uses the supplied star entanglement, no persistent hub quantum system, and no nonlocal endpoint operation. After the matching is requested, compare the recovered $`\sigma`$ with the specified canonical target $`v_M`$; its fidelity is $`\langle v_M|\sigma|v_M\rangle`$. Mixed $`\sigma`$ can equivalently be obtained by classical randomization of pure-state preparation strategies. Consequently the semidefinite optimum is physically attained without relying on postselection or choosing a different early state once the demand is known.

### Universal matching family

For all perfect matchings on $`2t`$ users, the number of requests is $`m=(2t-1)!!`$. Fix any reference matching $`M`$. The component-count generating polynomial is

```math
Z_t(x)=\sum_{N}x^{c(M,N)}=\prod_{j=0}^{t-1}(x+2j).
```

Proof: remove a reference edge $`(a,b)`$. If it is also in $`N`$, its component is removed, giving a factor $`x`$ and a matching on the remaining vertices. Otherwise $`N`$ contains edges $`(a,u)`$ and $`(b,v)`$ with distinct $`u,v`$ in the remaining vertices. Replace them by $`(u,v)`$ and remove $`(a,b)`$. The corresponding alternating path contracts without changing the number of components. Inverting this deletion chooses one of the $`t-1`$ edges of the smaller $`N`$ and one of its two orientations. Thus $`Z_t(x)=[x+2(t-1)]Z_{t-1}(x)`$, with $`Z_0(x)=1`$.

It follows that every Gram row has sum $`2^{-t}Z_t(2)=t!`$, and the nonnegative symmetric Gram matrix has largest eigenvalue $`t!`$ (the all-ones vector achieves the constant row sum, which is also a norm bound). Uniform demand prior therefore gives $`F^*(0)\le t!/m`$. The normalized client state proportional to $`\sum_M |v_M\rangle`$ attains this fidelity separately for every matching: its norm squared before normalization is $`mt!`$ and each overlap with $`v_M`$ is $`t!`$. We obtain

```math
\boxed{F^*(0)=\frac{t!}{(2t-1)!!}=\frac{2^t}{\binom{2t}{t}}\sim\sqrt{\pi t}\,2^{-t}.}
```

For example, the values on 2, 4, 6 and 8 users are respectively $`1`$, $`2/3`$, $`2/5`$ and $`8/35`$. These are global joint fidelities with no retained hub qubits. They go to zero as the number of users increases, despite arbitrary classical preprocessing and outcome-dependent local unitary corrections.

## Boundaries

The two-demand equality assumes perfect initially supplied Bell links and a fixed integer qubit budget. The zero-memory family optimization assumes the same input, no other shared quantum resource, and pure product-of-Bell-pairs targets. The overlap/Gram method permits arbitrary local unitary corrections and all-outcome instruments at the hub, but does not establish approximate optimality under additional client LOCC, arbitrary client CPTP operations, stochastic lossy links, or noisy memory. It also does not settle the positive-memory minimax frontier for three or more matchings or claim minimum transient resources. The exact pairwise overlap, finite-memory bound, matching two-basis construction, and zero-memory semidefinite optimization are separate statements; they should not be extrapolated to these other regimes without proof.
