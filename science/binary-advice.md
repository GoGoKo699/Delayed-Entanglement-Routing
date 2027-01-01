# How valuable is a partial hint about either of two future matchings?

**For two equally likely Bell matching requests, the entire optimum at fixed hub qubits and a mutual information budget is attained by symmetric binary advice and a biased early measurement.**

Take two distinct perfect matchings of the same n users with ideal Bell links to a hub. The request X is a fair bit. Before compressing the hub qubits the hub receives a classical message Y correlated with X and independent of the links. Charge all early information, including any shared seed, by I(X;Y) ≤ I bits, 0 ≤ I ≤ 1. After compression the hub has k qubits and unrestricted classical storage. Then the full request arrives. Keep the [endpoint restrictions](fidelity-frontier.md) and score the unconditional squared fidelity of the entire requested Bell product.

Let c count cycles of the union, including doubled edges, and let s = min(1,2^((k−n+2c)/2)). Write h₂ for binary entropy in bits. Find the unique e in [0,1/2] with h₂(e) = 1−I. The optimal mean fidelity is

> [1 + √(1−4e(1−e)(1−s²))]/2.

The attaining policy also has the same fidelity conditional on either request. This gives the corresponding worst-request optimum under the same fair-input information budget. The [many-request asymptotic rates](advice-rates.md) use a different growing ensemble.

## The switch with a biased posterior

Condition on Y and let p be the posterior probability of the first matching. The weighted overlap bound from [the two-demand proof](fidelity-frontier.md) is the top eigenvalue of the matrix with diagonal p,1−p and off-diagonal s√(p(1−p)). The early measurement outcome cannot further bias the request conditional on Y. The bound equals

> f(p) = [1 + √(1−4p(1−p)(1−s²))]/2.

For s = 1 full delivery is possible. Otherwise keep k of the n−2c logical qubits after the common checks. Let u and v be the all-zero and all-plus states of the remaining logical qubits, whose overlap is s. Replace the symmetric early seed in that construction by the top eigenvector of p uu* + (1−p) vv*. The same Pauli orbit gives a normalized POVM and known correction labels for either basis. Its weighted whole-product fidelity is the same top eigenvalue f(p), since the two columns √p u and √(1−p) v have exactly the preceding Gram matrix. This attains the posterior bound even when the competing decoder is allowed arbitrary local unitary corrections.

## Which message distribution?

Let z = (2p−1)². The information used on average is the mean of

> g(z) = 1−h₂((1−√z)/2).

This function increases and is convex. In natural units it is the sum of z^j divided by 2j(2j−1) over j ≥ 1, by the log series with continuity at the endpoint. Therefore E z ≤ g⁻¹(I). The conditional fidelity equals (1+√(s²+(1−s²)z))/2, increasing and concave in z. Jensen gives the stated upper bound.

Flip the true request with probability e to create the early message. Its two posteriors p=e and p=1−e have equal z, attaining both inequalities. Choose the two early seeds related by swapping logical X and Z to ensure equal conditional performance. At every interior information budget and s < 1, revealing the request perfectly on a random fraction I of trials and hiding it otherwise is strictly inferior because z then takes both endpoint values.

## A reproducible check

Diagonalize the weighted pair of projectors with overlap one half and a three-to-one posterior. Compare the score with a message that sometimes discloses the whole request. Run `python3 verification/check_binary_advice.py` from the repository root with Python 3.10 or later. The last line should be `OK`. The finite calculation illustrates the mechanism. The proof above supplies the general guarantee.

[Project overview](../README.md) · [Check the computation](../verification/check_binary_advice.py)
