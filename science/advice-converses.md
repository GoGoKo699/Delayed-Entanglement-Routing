# Converse appendix: one-bit, one-qubit routing

The [main result](one-bit-advice.md) specifies the operational task, all 32 advice splits, and an attaining protocol in the restricted model. This appendix proves the restricted exact optimum and the stronger upper bound for arbitrary late POVMs and endpoint unitaries.

## Conditional score operators

Condition on an early classical flag in one advice cell. For demand $`\pi`$, the late measurement has effects $`E_{\pi i}`$ summing to identity on the retained register H. Absorb each individual-unitary correction into the corresponding Bell-product target vector $`\phi_{\pi i}`$. The expectation of

```math
W_\pi=\sum_i|\phi_{\pi i}\rangle\langle\phi_{\pi i}|\otimes E_{\pi i},
\qquad 0\le W_\pi\le I
```

is the conditional all-trials fidelity. Thus an advice-cell sum is at most the operator norm of the sum of its W operators. Rank-one refine the POVM, copying corrections to suboutcomes. For H of dimension two, write each nonzero refined effect as $`2w_i|u_i\rangle\langle u_i|`$, with w positive summing to one and u unit. (A one-dimensional H can be padded to two.) Let $`V_\pi`$ have columns $`\sqrt{2w_i}\,\phi_{\pi i}\otimes u_i`$, so that $`W_\pi=V_\pi V_\pi^\dagger`$. The row operator collecting all V blocks and its Gram matrix have the same squared norm:

```math
\Big\|\sum_{\pi\in S} W_\pi\Big\|=\big\|[V_\pi^\dagger V_\sigma]_{\pi,\sigma\in S}\big\|.
```

The latter is bounded by the largest eigenvalue of the nonnegative symmetric scalar matrix whose entries bound block norms. This follows from applying the triangle inequality to each block row, then taking the Euclidean norm over the rows. Diagonal entries are at most one; off-diagonal norms are bounded by the Hilbert–Schmidt estimate $`\sqrt D G_{\pi\sigma}`$, because $`\operatorname{Tr} W_\pi W_\sigma\le D G_{\pi\sigma}^2`$ with retained dimension D. This proves the raw Gram bound in the main result for all early flags, with no stabilizer restriction.

## Sharp projective-Pauli bound

Here late readout is restricted to a binary projective measurement (or a trivial measurement) and corrections to individual Pauli operators. There are two orthonormal memory basis vectors and corresponding Bell-label product vectors for every demand. A trivial readout is modeled with identical correction labels for both outcomes.

For two demands, the 2-by-2 overlap block has entries equal to target overlaps times entries of a unitary relating the memory bases. If each column has at most one nonzero target overlap, the two rows have disjoint supports, and each row norm is at most the canonical absolute overlap bound G. Thus the block norm is at most G; the transposed statement also holds. If both correction labels for a demand are identical, the corresponding overlap block is a unitary multiplied by a diagonal matrix of target overlaps (or its adjoint), so its norm is again at most G.

A Bell-label product carries two bits per edge. Two such products of differing matchings are orthogonal if their eigenvalues for either global X or Z parity disagree; they are also orthogonal if their label on any common edge disagrees.

- If a demand's two outcomes have different global parities, each target of any other demand overlaps at most one of those outcomes. Hence the cross block norm is at most G.
- Otherwise, if the labels are distinct and have the same global parities, the XOR of their three edgewise two-bit differences is zero. At least two edges have differing labels, so at most one edge has an unchanged label.
- For two opposite-parity demands exactly one edge is common. For each demand, its three opposite-parity neighbors correspond to the three different common edges. If the common edge label varies across its two outcomes, any target of the neighbor overlaps at most one outcome, giving a cross block norm at most 1/2.

Consequently every demand can have at most one opposite-parity neighbor with overlap block norm potentially exceeding 1/2; the potentially enhanced links form a partial matching in the even-odd bipartite graph. Such a link has the raw bound $`\sqrt2/2`$. Same-parity blocks have raw bound $`\sqrt2/4`$. A final scalar majorant is therefore diagonal 1, all same-parity off-diagonals $`\sqrt2/4`$, cross-parity entries 1/2 except an arbitrary *maximum matching* of enhanced entries $`\sqrt2/2`$. Any partial matching extends to one of maximum size; reorder demands within each parity class, then increase entries to majorize. All maximum matchings yield the same eigenvalues. In the balanced four-demand cell its constant row sum is

```math
1+\frac{\sqrt2}{4}+\frac12+\frac{\sqrt2}{2}
=\frac32+\frac{3\sqrt2}{4}.
```

Evaluating these matrices for the 32 splits gives the final column of the [partition table](one-bit-advice.md#bell-product-geometry-and-all-bit-partitions), maximized by an opposite-parity pair against its complement. The explicit construction attains the maximum exactly. The discrete orthogonality argument does **not** extend automatically to nonprojective POVMs or non-Pauli corrections.

## Qubit-frame inequality excludes a singleton cell

For unrestricted late POVMs set $`S_\pi=\sum_i w_i n_i n_i^T`$, where n is the unit Bloch vector of u. POVM normalization gives zero weighted mean of n and $`S_\pi`$ positive semidefinite with trace one. Entrywise absolute comparison bounds the off-diagonal Gram block norm by $`\sqrt2 G_{\pi\sigma}s`$, with s the operator norm of the nonnegative kernel

```math
K(i,j)=\sqrt{1+n_i\cdot n'_j}
```

mapping the weighted L2 space of the second outcome distribution into that of the first. The zero Bloch means imply that every weighted row and column has squared L2 norm one; hence s is at most one by its Hilbert–Schmidt norm.

Put $`k=3/2-\sqrt2`$ and $`\alpha=k/(1+2k)=(2-\sqrt2)/8`$. For t in [-1,1], the elementary bound

```math
\sqrt{1+t}\le1+t/2-kt^2
```

follows from $`(1+t/2-\sqrt{1+t})/t^2=1/[2(1+\sqrt{1+t})^2]\ge k`$ by continuity at zero. Thus each weighted row mean of K is at most $`1-k n_i^T S_\sigma n_i`$; similarly for columns.

For s positive choose nonnegative unit top singular functions h,g. The top singular value is attained for this Hilbert–Schmidt kernel, and absolute values do not decrease the objective. Cauchy–Schwarz on every row and column gives $`sh_i,sg_j\le1`$. Set $`\delta=1-s^2`$ and $`S_\pi^h=\sum_iw_i h_i^2 n_i n_i^T`$. The matrix $`S_\pi-s^2S_\pi^h`$ is positive semidefinite of trace delta, and analogously for the other demand. Since $`S_\sigma\le I`$, writing $`T=\operatorname{Tr}(S_\pi S_\sigma)`$ yields

```math
\operatorname{Tr}(S_\pi^h S_\sigma)\ge(T-\delta)/s^2,
\qquad \operatorname{Tr}(S_\pi S_\sigma^g)\ge(T-\delta)/s^2.
```

Use $`2hg\le h^2+g^2`$ and the weighted row and column means to obtain

```math
s=\mathbb E_{w,w'}[hgK]\le1-\frac{k}{2}
[\operatorname{Tr}(S_\pi^h S_\sigma)+\operatorname{Tr}(S_\pi S_\sigma^g)]
\le1-k(T-\delta)/s^2.
```

Rearranging gives $`T\le(1-s)(1+s+s^2/k)\le(1-s)(2+1/k)`$, hence $`s\le1-\alpha T`$ (also valid when s=0). The scalar Gram majorant for arbitrary corrections therefore has off-diagonals

```math
B'_{\pi\sigma}=\sqrt2 G_{\pi\sigma}
[1-\alpha\operatorname{Tr}(S_\pi S_\sigma)].
```

For a cell with five demands, using trace-one positive semidefinite matrices of dimension three gives

```math
\sum_{\pi<\sigma}\operatorname{Tr}(S_\pi S_\sigma)
=\frac{\operatorname{Tr}[(\sum_\pi S_\pi)^2]-\sum_\pi\operatorname{Tr}(S_\pi^2)}{2}
\ge\frac{25/3-5}{2}=5/3.
```

Let $`a=\sqrt2/4`$, $`b=\sqrt2/2`$, $`m=a(1-\alpha)`$ and $`\lambda_0`$ be the raw Gram eigenvalue of the (3,2) parity class. It equals $`1+(3\sqrt2+\sqrt{194})/8`$. For the Perron unit eigenvector x of the refined matrix, write $`X=\sum_i x_i`$ and let lambda be its largest eigenvalue. Off-diagonal entries are at least m and at most b, giving

```math
x_i\ge\frac{mX}{\lambda-1+m}\ge\frac{mX}{\lambda_0-1+m},
\qquad X^2\ge1+(\lambda-1)/b.
```

The first estimate is from the Perron equation and the second from the Rayleigh quotient. Comparing refined and raw Rayleigh quotients,

```math
\lambda_0-\lambda\ge p[1+(\lambda-1)/b],
\qquad
p=2a\alpha(5/3)\left(\frac{m}{\lambda_0-1+m}\right)^2.
```

Solving the linear inequality bounds the complete singleton/five-demand partition by

```math
\frac{1}{6}\left[1+\frac{\lambda_0-p(1-1/b)}{1+p/b}\right]
\approx0.710935413731538 < F_{\mathrm{ach}}.
```

The singleton contribution is at most one. All estimates apply to arbitrary local unitary target products and all early flags. Continuous outcomes can use integrals and the compact Hilbert–Schmidt kernel above; rank-one refinement can attach the old correction to every new suboutcome.

## Mixed-parity triple converse, with arbitrary retained-qubit POVMs

Let A,C be distinct same-parity permutations of three objects, and B an opposite-parity permutation. B shares exactly one edge with A and a *different* edge with C. For any allowed late measurement and local endpoint corrections in a fixed early branch, write
```math
W_J=\sum_x|\phi_{J,x}\rangle\langle\phi_{J,x}|\otimes E_{J,x},\qquad
\sum_x E_{J,x}=I_H,\quad \dim H\le2,
```
where each phi is a product of maximally entangled two-qubit states on matching J. These are positive contractions. We prove
```math
\|W_A+W_B+W_C\| \le
\frac{2+\sqrt2/4+\sqrt{(\sqrt2/4)^2+7/2}}2
\approx2.128748333529626.
```

### Quaternion intervals

Refine B's POVM to rank-one effects $`w_y|u_y\rangle\langle u_y|`$, with unit $`u_y`$, positive $`w_y`$, and $`\psi_y=\phi_{B,y}`$. Let $`Q_B`$ have columns $`q_y=\sqrt{w_y}\psi_y\otimes u_y`$, so $`W_B=Q_BQ_B^\dagger`$.

Fix outcomes y,z, put $`t=|\langle u_y,u_z\rangle|`$, and label B's edges by which A and C share (first and second, respectively, with the remaining edge third). Choose phases of the individual Bell states of $`\psi_y,\psi_z`$ so that their per-edge overlaps $`a,b,c`$ are nonnegative. Each Bell pair matrix is $`U/\sqrt2`$, and up to phase choose $`U\in SU(2)`$, which has real unit quaternion coordinates. Thus all the two-Bell-product overlaps here are real, and the chosen phases change at most an irrelevant overall phase of each matching product.

The scalar products of any unit real vector against two unit vectors with mutual scalar product a have product in $`[(a-1)/2,(a+1)/2]`$, by the eigenvalues of the symmetric outer product. On the common edge, this bounds the product of the two A-to-B edge overlaps. On the remaining four-cycle, choose endpoint-local unitaries to make the B_y edge quaternions identity. The B_z edge quaternions Q,R have scalar parts b,c. The two A cycle edge quaternions X,Y are arbitrary. Orient the four-cycle edges A-to-B, using coefficient matrices U for each pair. Then the normalized trace contraction on the cycle equals $`\tfrac12\operatorname{Tr}(X Y)`$, up to inversions of X,Y; for B_z the analogous trace equals $`\tfrac12\operatorname{Tr}(Q X R Y)`$ up to inversions of Q,R. Indeed, for matching products with edge coefficient matrices U_i and V_i on a transposition, the contraction is $`\operatorname{Tr}(U_1^\dagger V_1 U_2^\dagger V_2)/4`$. For fixed X, both normalized traces are real scalar products of Y with two unit quaternion vectors, whose mutual scalar product is $`\operatorname{Re}(Q X R X^{-1})`$, up to inversions and conjugations preserving their scalar parts. Quaternion conjugation rotates the vector part, so that mutual scalar product lies in $`[bc-h_a,bc+h_a]`$, where $`h_a=\sqrt{1-b^2}\sqrt{1-c^2}`$. Hence the product of normalized cycle traces is in $`[(bc-h_a-1)/2,(bc+h_a+1)/2]`$.

The total overlap normalization on both cycles is $`1/2`$ times the common-edge scalar product and normalized four-cycle trace. Multiplying the intervals and the squared normalization $`1/4`$, every A target phi satisfies
```math
L_a\le\langle\psi_y|\phi\rangle\langle\phi|\psi_z\rangle\le U_a,
\quad U_a=\frac{(1+a)(1+bc+h_a)}{16},
\quad -L_a=\frac{\max((1-a)(1+bc+h_a),(1+a)(1-bc+h_a))}{16}.
```
In particular $`U_a\ge -L_a\ge0`$. C has the bounds $`L_b,U_b`$ by swapping a,b.

For J=A,C, the operator
```math
M_J=\sum_x\langle\psi_y|\phi_{J,x}\rangle\langle\phi_{J,x}|\psi_z\rangle E_{J,x}
```
is Hermitian under the chosen phases and lies between its interval endpoints times identity. Consequently
```math
|\langle u_y|M_J|u_z\rangle|
\le (U-L)/2+t(U+L)/2.
```
A common overall phase, if present, drops out of the absolute value. Thus the yz entry of $`Q_B^\dagger(W_A+W_C)Q_B`$ has magnitude at most $`\sqrt{w_yw_z} f(t)`$, where
```math
f(t)=\tfrac12[(1+t)(U_a+U_b)+(1-t)(-L_a-L_b)].
```

### Scalar bound

For all a,b,c,t in [0,1], $`f(t)\le(3+t^2)/8`$.

Indeed $`16 f(t)`$ is the sum of two maxima, the first selecting
```math
F_a=(1+at)(1+bc+h_a),\qquad S_a=(1+a)(1+h_a+tbc)
```
and the other selecting $`F_b,S_b`$ formed by swapping a,b. We show each possible sum is at most $`6+2t^2`$.

- FF: $`F_a+F_b\le4(1+t)\le6+2t^2`$, since $`bc+h_a\le1`$.
- SS: Set $`m=(a+b)/2`$. The sum is $`2+a+b+H\sqrt{1-c^2}+tcK`$, where $`H=(1+a)\sqrt{1-b^2}+(1+b)\sqrt{1-a^2}`$, $`K=a+b+2ab`$. Weighted Cauchy and $`ab\le m^2`$ give
```math
H^2\le (2+a+b)[(1+a)(1-b^2)+(1+b)(1-a^2)]
\le4(1+m)^2(1-m^2).
```
Also $`K\le2m(1+m)`$, so Cauchy in c bounds the sum by $`2(1+m)(1+\sqrt{1-(1-t^2)m^2})`$. Set $`x=m,y=\sqrt{1-(1-t^2)m^2}`$. Since $`x^2+y^2\le1+t^2`$,
```math
(1+x)(1+y)\le(1+\sqrt{(1+t^2)/2})^2\le3+t^2,
```
the last step following from $`(3/2+t^2/2)^2-(2+2t^2)=(1-t^2)^2/4\ge0`$.
- FS (and SF by swapping): Put $`x=at,y=b,L=2+x+y,u=1-t^2`$. The sum equals
```math
L+H\sqrt{1-c^2}+Kc,\quad H=(1+x)\sqrt{1-y^2}+(1+y)\sqrt{1-a^2},\quad
K=(1+x)y+(1+y)x.
```
Vector Cauchy bounds this by $`L+\sqrt{L[L-(1+y)ua^2]}`$: the vector (H,K) is a weighted sum of two vectors of squared norms 1 and $`1-ua^2`$. Both factors under the root and L are nonnegative and nondecreasing in y, so replace y by 1. Then arithmetic-geometric mean gives
```math
3+at+\sqrt{(3+at)(3+at-2ua^2)}\le6+2at-ua^2\le6+2t^2.
```
For the last step, if $`u\ge1/2`$, the quadratic $`2at-ua^2`$ has unconstrained maximum $`t^2/u\le2t^2`$; if $`u<1/2`$, then $`t/u>1`$, hence it is increasing in a on [0,1] and at a=1 has $`2t-u\le2t^2`$ by $`(1-t)^2\ge0`$.

### Schur row estimate and Gram norm

Use weights $`\sqrt{w_y}`$ in the Schur row estimate for the elementwise absolute-value matrix bounding $`Q_B^\dagger(W_A+W_C)Q_B`$. Since the POVM sums to identity,
```math
\sum_z w_z=2,\qquad \sum_z w_z|\langle u_y,u_z\rangle|^2=1.
```
Every weighted row sum is therefore at most $`\sum_z w_z(3+|\langle u_y,u_z\rangle|^2)/8=7/8`$. A one-dimensional branch can be padded to dimension two. Continuous outcomes obey the same weighted integral Schur test after rank-one refinement of their densities with respect to the trace measure (or finite approximation by grouping on compact correction/effect spaces). Thus
```math
\|\sqrt{W_A+W_C}\sqrt{W_B}\|^2=\|Q_B^\dagger(W_A+W_C)Q_B\|\le7/8.
```
For A,C the ordinary pair Gram bound gives $`\|W_A+W_C\|\le1+\sqrt2/4`$. The Gram matrix of the row $`[\sqrt{W_A+W_C}\ \sqrt{W_B}]`$ is norm bounded by the larger eigenvalue of
```math
\begin{pmatrix}1+\sqrt2/4&\sqrt{7/8}\\ \sqrt{7/8}&1\end{pmatrix}.
```
Consequently any mixed 3+3 advice split has average at most $`(2+\sqrt2/4+\sqrt{29/8})/6\approx0.709582777843209`$, strictly below the benchmark $`5(1+1/\sqrt2)/12=0.7112944921610614`$. The all-same-parity 3+3 split is bounded by the smaller ordinary Gram cap $`(1+\sqrt2/2)/3`$.

### Quartet extension

For a 2+2 parity quartet put $`X=W_{A_1}+W_{A_2}`$ and $`Y=W_{B_1}+W_{B_2}`$. By the mixed-center result applied separately to B_1,B_2, $`\|\sqrt X W_{B_i}\sqrt X\|\le7/8`$. Since both terms are positive, $`\|\sqrt X Y\sqrt X\|\le7/4`$. Also $`\|X\|,\|Y\|\le1+\sqrt2/4`$. The block Gram bound gives
```math
\|X+Y\|\le1+\sqrt2/4+\sqrt7/2.
```
The other advice arm, an opposite-parity pair, is capped by $`1+1/\sqrt2`$. The combined average is capped by
```math
\frac{2+3\sqrt2/4+\sqrt7/2}{6},
```
strictly below the ordinary Gram cap 0.745812289025486 but still strictly above the known benchmark. Hence only the opposite-parity 2+4 advice partitions remain potentially competitive.
