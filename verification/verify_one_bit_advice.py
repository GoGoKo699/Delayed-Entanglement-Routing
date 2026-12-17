"""Check finite geometry, restricted score and converse margins.

No numerical check here certifies optimisation over arbitrary instruments.
"""
from collections import Counter
from itertools import permutations, product
from math import sqrt
import numpy as np

P = list(permutations(range(3)))
parity = [sum(p[i] > p[j] for i in range(3) for j in range(i+1, 3)) % 2 for p in P]
G = np.array([[1. if i == j else .5 if parity[i] != parity[j] else .25
               for j in range(6)] for i in range(6)])
V = np.zeros((6, 64))
basis = np.zeros((6, 64, 64))
labels = list(product(range(4), repeat=3))
for k, p in enumerate(P):
    for j, label in enumerate(labels):
        shift = sum((label[i] & 1) << p[i] for i in range(3))
        phase = sum((label[i] >> 1) << i for i in range(3))
        for a in range(8):
            b = sum(((a >> i) & 1) << p[i] for i in range(3))
            basis[k, j, a+8*(b ^ shift)] = (-1)**((phase & a).bit_count())/sqrt(8)
    V[k] = basis[k, 0]
assert np.allclose(V @ V.T, G)
for k in range(6):
    assert np.allclose(basis[k] @ basis[k].T, np.eye(64))
    for j in range(k):
        overlap = np.abs(basis[k] @ basis[j].T)
        assert np.all((overlap < 1e-12) | np.isclose(overlap, G[k, j]))
        for a, l in enumerate(labels):
            for b, m in enumerate(labels):
                if l[0] ^ l[1] ^ l[2] != m[0] ^ m[1] ^ m[2]:
                    assert overlap[a, b] < 1e-12
                if parity[k] != parity[j]:
                    edge, = [i for i in range(3) if P[k][i] == P[j][i]]
                    if l[edge] != m[edge]:
                        assert overlap[a, b] < 1e-12
print("PASS: six canonical Gram vectors; all 15 Bell-label overlap matrices and syndrome zeros.")

def eig(M):
    return np.linalg.eigvalsh(M)[-1] if len(M) else 0.

def bound(A, D):
    return eig(np.minimum(1, sqrt(D)*G[np.ix_(A, A)]))

def restricted(A):
    E = [i for i in A if parity[i] == 0]
    O = [i for i in A if parity[i] == 1]
    B = G[np.ix_(A,A)].copy()
    for i in range(len(A)):
        for j in range(i):
            if parity[A[i]] == parity[A[j]]:
                B[i,j] = B[j,i] = sqrt(2)/4
    for u,v in zip(E,O):
        B[A.index(u),A.index(v)] = B[A.index(v),A.index(u)] = sqrt(2)/2
    return eig(B)

groups = {}
rows = []
for mask in range(32):
    A = [i for i in range(5) if mask >> i & 1]
    B = [i for i in range(6) if i not in A]
    e = sum(parity[i] == 0 for i in A)
    o = len(A)-e
    key = min((e,o),(o,e),(3-e,3-o),(3-o,3-e))
    row = tuple((f(A)+f(B))/6 for f in
                (lambda A: bound(A, 1), lambda A: bound(A, 2), restricted))
    groups.setdefault(key, []).append(row)
    rows.append(row)
F = 5*(1+1/sqrt(2))/12
assert Counter({k:len(v) for k,v in groups.items()}) == {
    (0,0):1, (0,1):6, (0,2):6, (0,3):1, (1,1):9, (1,2):9,
}
assert np.allclose(np.max(rows, axis=0), [5/8,(2+7*sqrt(2)/4)/6,F])
print("Parity counts | count | D=1 exact | D=2 raw Gram upper | restricted upper")
for k, vals in sorted(groups.items()):
    assert np.allclose(vals, vals[0])
    print(k, len(vals), *[f"{x:.12f}" for x in vals[0]])

# In zero-based bit order A1..A3, B1..B3, X_L flips A3 and B1;
# Z_L is the parity sign of bits A3 and B2. Use the +Z_L basis and
# its X_L-translated partner to realize the encoded coordinates explicitly.
xmask = (1 << 2) | (1 << 3)
zmask = (1 << 2) | (1 << 4)
plus_z = [j for j in range(64) if (j & zmask).bit_count() % 2 == 0]
minus_z = [j ^ xmask for j in plus_z]
C = np.eye(64)[plus_z+minus_z]
assert np.allclose(C.T @ C, np.eye(64))
four = [i for i,p in enumerate(P) if p[2] != 2]
two = [i for i,p in enumerate(P) if p[2] == 2]
assert len(two) == 2 and len(four) == 4
w = []
for i in four:
    v = (C @ V[i]).reshape(2,32)
    if P[i][2] == 0:
        assert np.allclose(v[0], v[1])
        w.append(sqrt(2)*v[0])
    else:
        assert np.allclose(v[1], 0)
        w.append(v[0])
w = np.array(w)
R = 3/2+3*sqrt(2)/4
assert np.allclose((w @ w.T).sum(axis=1), R)
psi = w.sum(axis=0)
psi /= np.linalg.norm(psi)
assert np.allclose(np.abs(w @ psi)**2, R/4)
# The rank-one Pauli orbit on the other five logical qubits is complete.
effect_sum = np.zeros((32,32))
for a,b in product(range(32),repeat=2):
    t = np.array([(-1)**((b & j).bit_count())*psi[j ^ a] for j in range(32)])
    effect_sum += np.outer(t,t)/32
assert np.allclose(effect_sum,np.eye(32))
assert np.isclose((1+1/sqrt(2)+R)/6,F)
print(f"PASS: explicit four-target factorization, Pauli orbit and attained fidelity {F:.12f}.")

# Strong qubit-frame bound for singleton/five and mixed triple bound.
a = sqrt(2)/4
b = sqrt(2)/2
alpha = (2-sqrt(2))/8
m = a*(1-alpha)
lam0 = 1+(3*sqrt(2)+sqrt(194))/8
p = 2*a*alpha*(5/3)*(m/(lam0-1+m))**2
five_upper = (1+(lam0-p*(1-1/b))/(1+p/b))/6
mixed_upper = (2+a+sqrt(a*a+7/2))/6
quartet_upper = (2+3*sqrt(2)/4+sqrt(7)/2)/6
assert five_upper < F and mixed_upper < F < quartet_upper
assert np.isclose(five_upper, .710935413731538)
assert np.isclose(mixed_upper, .709582777843209)
assert np.isclose(quartet_upper, .730589304552019)
# Every class apart from the opposite-parity pair / balanced quartet is
# strictly excluded by the raw Gram bound or an analytical refinement.
for k, vals in groups.items():
    if k == (1,1):
        continue
    ub = five_upper if k == (0,1) else mixed_upper if k == (1,2) else vals[0][1]
    assert ub < F
print(f"PASS: global singleton/five {five_upper:.12f}; mixed 3+3 {mixed_upper:.12f}; unrestricted {quartet_upper:.12f}.")
