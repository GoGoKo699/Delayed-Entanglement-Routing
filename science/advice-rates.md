# How many early bits replace a hub qubit?

[Model](model.md) · [Exact memory law](memory-law.md) · [Six-user example](one-bit-advice.md) · [Checks](../verification/README.md)

A hub has one ideal Bell link to each of $`2t`$ users. An early message can name pairs that the hub may connect immediately. It can also do something cheaper. It can identify a **closed set of users**, promising that all their partners lie inside the set, without naming a single pair. These two uses of the message together give the optimal exponential decay of joint fidelity below the threshold for perfect routing.

## Experiment

Use the [delayed-demand experiment](model.md) after all links arrive. A uniformly random request $`M`$ comes from one of two families. Let $`N_u`$ count requests on $`u`$ pairs in that family.

| Family | $`N_u`$ | $`\lambda`$ |
| --- | --- | --- |
| Bipartite, one partner across the divide for each left user | $`u!`$ | 1 |
| All perfect matchings | $`(2u-1)!!`$ | 2 |

Set $`N_0=1`$. In either family the ratio $`N_{u+1}/N_u`$ equals $`1+\lambda u`$.

1. A helper knows the request and can send a classical message $`A`$ before hub compression. The rule can be stochastic. Any public seed $`U`$ is independent of the request and of the links. There is no feedback, other side information or extra entanglement.
2. The hub can keep unlimited classical records and at most $`k`$ qubits on **every** branch. All persistent quantum systems count. Take $`0\le k\le 2t`$ integral.
3. The full request becomes known. The hub may perform any measurement and broadcast its result. Each user may apply a local unitary. Score the squared fidelity to the **whole** Bell product, averaged over requests and all outcomes. Denote this mean by $`F`$.

We compare a hard alphabet of $`K`$ possible messages per seed with a bound on mutual information $`I(M;A,U)`$. Include the seed in this second cost because a random key could otherwise hide all the information in a message. The hub's own records derive from the advice and independent resources. They bring no additional request information before reveal. Logs are base two. A fixed-length code uses $`\lceil\log K\rceil`$ bits.

## Results

Put $`m=\min(t,1+\lfloor k/2\rfloor)`$. Perfect delivery requires and suffices to have $`K=N_t/N_m`$ available labels. Its minimum information cost is $`\log(N_t/N_m)`$.

Let $`k/(2t)\to\rho`$ with $`0\le\rho\lt1`$. For any fixed required mean fidelity $`F_0\in(0,1]`$, the minimum costs obey

```math
\begin{aligned}
\log K_{\min}&=(1-\rho+o(1))t\log t,\\
I_{\min}&=(F_0(1-\rho)+o(1))t\log t .
\end{aligned}
```

Under a hard alphabet, allowing a fixed infidelity saves at most order $`t`$ bits. Under the information constraint, supplying the entire exact message on just a fraction of the trials is optimal to leading order.

For a hard alphabet with $`\log K/(t\log t)\to\alpha`$ strictly between zero and $`1-\rho`$, the best fidelity satisfies

```math
\lim_{t\to\infty}-\frac{\log F_{\mathrm{opt}}}{t}
=1-\rho-\alpha .
```

For instance, if the hub stores half the user count in qubits and the message uses one quarter of the leading request entropy, the optimal whole-product fidelity falls as $`2^{-t/4+o(t)}`$. Above the threshold in leading rate, exact delivery is feasible for all sufficiently large $`t`$. The leading rate alone does not resolve the boundary.

## Exact delivery

For each message and seed of positive probability, the hub must serve every request of positive posterior probability perfectly. For continuous seeds the same statement holds almost surely, since there are finitely many requests. Let the components of this support's union graph contain $`2m_i`$ vertices each. Each component is internally paired in every supported demand and is balanced for bipartite demands. By the [graph law](memory-law.md),

```math
\sum_i(m_i-1)\le\lfloor k/2\rfloor,
\qquad
|\mathrm{support}|\le\prod_i N_{m_i}\le N_m .
```

Indeed, moving one pair from the smaller of two components of sizes at least two pairs to the larger one increases the product, by the increasing successive ratios. Repeat until all but one component have one pair. The support bound gives both the covering bound $`K N_m\ge N_t`$ and the entropy bound $`H(M\mid A,U)\le\log N_m`$.

To attain them, repeatedly announce the partner of the least remaining user, choosing that user on the left in the bipartite family. Remove both endpoints and stop when $`m`$ pairs remain. Every transcript leaves exactly $`N_m`$ equiprobable completions. Connect the specified pairs early and use the common parity checks on the remaining users. This costs $`2m-2\le k`$ qubits. For example, eight users and two qubits require 12 labels for bipartite demands and 35 for unrestricted demands.

## From a pair overlap to a list of requests

Fix the seed and a message. Write $`f(M)`$ for the score of this particular strategy when asked for $`M`$, including its early flags. Define any missing late responses arbitrarily. For requests $`M,L`$, let $`j(M,L)=t-c(M,L)`$ where $`c`$ counts alternating cycles including common edges. For every nonempty set $`C`$ of requests,

```math
\sum_{M\in C} f(M)
\le\max_{M\in C}\sum_{L\in C}
\min\{1,2^{k/2-j(M,L)}\}. \qquad (1)
```

To prove this, work at a fixed early flag. The user and retained hub state is common to all requests once the advice and flag have been fixed. The [two-demand argument](fidelity-frontier.md) represents the late score for $`M`$ by a positive contraction $`W_M`$. Any two corrected Bell products have overlap at most $`2^{-j(M,L)}`$ by contracting the unitaries around the cycles. Summing the squared overlaps against the traces of products of late measurement effects gives

```math
\mathrm{Tr}(W_M W_L)\le 2^{k-2j(M,L)} .
```

The factor $`2^k`$ bounds the trace of the identity on the retained register. This step includes arbitrary late POVMs. For the operator row with blocks $`\sqrt{W_M}`$, the squared norm is both the norm of the sum of effects and the norm of the block Gram matrix. The block indexed by $`M,L`$ has norm at most one by contraction, and at most the square root of the last trace by the Hilbert–Schmidt inequality. Bounding each block in the quadratic form by its norm times the two vector lengths gives the maximum scalar row sum, using $`2xy\le x^2+y^2`$ and symmetry. Average the resulting common bound over flags. This proves (1).

### Count the close requests

For each fixed $`M`$, the number of $`L`$ at distance $`j`$ is the coefficient of $`z^j`$ in

```math
P_t(z)=\prod_{i=0}^{t-1}(1+\lambda i z).
```

Delete the endpoints of one reference edge. A common edge contributes a separate cycle, leaving the distance unchanged. Otherwise join the two orphaned partners in the other matching. The cycle shortens but stays connected, so the distance falls by one. To reverse this second operation choose any of the $`t-1`$ edges and one of $`\lambda`$ legal orientations. This proves the product recursively. Using just one orientation for unrestricted matching would miss half the distance-one neighbors.

Let $`V_t(b)`$ sum the coefficients through degree $`b`$, for an integer $`0\le b\le t`$. Each coefficient of degree $`j`$ is at most $`\binom tj(\lambda t)^j`$, so $`V_t(b)\le(1+\lambda)^t t^b`$. Write $`\beta=2^{k/2-b-1}`$. Separating distances through $`b`$ from the rest in (1) gives

```math
\sum_{M\in C}f(M)\le V_t(b)+|C|\beta .
\qquad (2)
```

## A hard alphabet

For each seed, assign every request to a message with the best score. This can only improve a stochastic strategy. The resulting cells are disjoint. Summing (2) over them and averaging seeds proves

```math
F\le K V_t(b)/N_t + \beta . \qquad (3)
```

Choose $`b=\lceil k/2+\log(1/F_0)\rceil`$ so that $`\beta\le F_0/2`$. If this exceeds $`t`$ the finite bound is unnecessary. For fixed $`\rho\lt1`$ it fits eventually. Then $`\log K\ge\log N_t-(k/2)\log t-O_{F_0}(t)`$. Stirling's estimate gives $`\log N_u=u\log u+O(u)`$ in both families. In particular $`\log N_m=(k/2)\log t+O(t)`$ uniformly, since $`x\log x`$ is bounded on the unit interval by continuity at zero. The exact protocol now gives the claimed threshold and additive bound.

For the interior exponent, fix small $`\epsilon\gt0`$ and set $`b=\lfloor(1-\alpha-\epsilon)t\rfloor`$. The first term in (3) is at most $`2^{(-\epsilon+o(1))t\log t}`$ and the second is $`2^{-(1-\rho-\alpha-\epsilon+o(1))t}`$. This bounds the fidelity from above.

For the reverse bound announce $`\ell=\lfloor(\alpha-\epsilon)t\rfloor`$ pairs by the prefix rule. The helper also chooses $`m`$ other requested pairs and sends the **set** of their $`2m`$ endpoints using a membership mask of $`2t`$ bits. These pairs exist for large $`t`$. The first part needs at most $`\ell\log(2t)`$ bits before rounding. Hence the entire message fits for all large $`t`$ at fixed $`0\lt\epsilon\lt\min(\alpha,1-\rho-\alpha)`$.

Swap the announced pairs and compress the closed set exactly. On every outside link the hub measures its half in the computational basis, and the user flips the resulting state to zero when necessary. Each remaining pair scores $`1/2`$, so the product scores $`2^{-(t-\ell-m)}`$ for every demand. A fixed set of vertices could have partners outside it. The paid membership mask is what makes the factorization valid. Send $`\epsilon`$ to zero after the large-system limit. This construction needs order $`t`$ additional bits and gives no matching exponent for general sublinear advice.

## A mutual information budget

For each message and seed form the list with $`f(M)\ge\delta`$, for fixed $`0\lt\delta\lt F_0`$. Choose $`b=\lceil k/2+\log(1/\delta)\rceil`$ as above. Equation (2) bounds each list size by $`2V_t(b)/\delta`$. Under the true joint law the event that the request belongs to its list has probability $`p\ge(F_0-\delta)/(1-\delta)`$ because all scores are at most one. Under the product of the two marginals its probability is $`q\le 2V_t(b)/(\delta N_t)`$.

Group the relative entropy terms by the event and its complement. The log-sum inequality gives the binary relative entropy as a lower bound. Dropping the nonnegative complement cross-entropy and using binary entropy at most one gives

```math
I(M;A,U)\ge p\log(1/q)-1.
```

Divide by $`t\log t`$, take the large-system limit and then send $`\delta`$ down to zero. Conversely, with probability $`F_0`$ independent of the demand, send the exact prefix. Otherwise send an erasure symbol. The mean fidelity is at least $`F_0`$, with all erased trials counted. The reveal event carries no request information, so the cost is exactly $`F_0\log(N_t/N_m)`$. The hard alphabet still has to accommodate every prefix.

## No advance information

For either uniform family the optimal fidelity stays bounded away from zero **if and only if** $`2t-k`$ stays bounded. Measure all unretained links in the computational basis and do the same for their partners after reveal. The number of affected pairs is at most $`2t-k`$, which guarantees at least $`2^{-(2t-k)}`$ after local corrections.

For necessity, take $`L\le t`$ distinct consecutive cyclic shifts between the sides. Two shifts differing by $`h`$ give $`\gcd(t,h)\le L-1`$ cycles. Randomly relabel one side for bipartite requests or all vertices for unrestricted requests. Each individual request is now uniform. Since the strategy receives no advance information, apply (1) to every relabeling and average to obtain

```math
F\le 1/L+2^{k/2-t+L-1}.
```

Along any subsequence with diverging deficit choose $`L`$ growing to infinity more slowly than the deficit. The bound tends to zero. It does not determine the curve at a fixed deficit or settle the unrestricted [six-user quartet](advice-converses.md).
