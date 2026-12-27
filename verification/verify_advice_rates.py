"""Finite controls for the uniform delayed matching experiment."""
from collections import Counter
from itertools import permutations
from math import factorial, log2, prod

import numpy as np


def matchings(free):
    """Pair the smallest remaining label first."""
    if not free:
        yield ()
        return
    for partner in free[1:]:
        rest = tuple(v for v in free[1:] if v != partner)
        for tail in matchings(rest):
            yield ((free[0], partner),) + tail


def distance(first, second):
    graph = {}
    for u, v in first + second:
        graph.setdefault(u, set()).add(v)
        graph.setdefault(v, set()).add(u)
    unseen = set(graph)
    cycles = 0
    while unseen:
        cycles += 1
        stack = [unseen.pop()]
        while stack:
            neighbors = graph[stack.pop()] & unseen
            unseen -= neighbors
            stack.extend(neighbors)
    return len(first) - cycles


def partitions(t, minimum=1):
    if t == 0:
        yield ()
    for k in range(minimum, t + 1):
        for tail in partitions(t - k, k):
            yield (k,) + tail


def check_counts(orientations, t):
    def count(u):
        return prod(1 + orientations * i for i in range(u))

    if orientations == 1:
        demands = [tuple(enumerate(p)) for p in permutations(range(t, 2*t))]
    else:
        demands = list(matchings(tuple(range(2*t))))
    assert len(demands) == count(t)
    histogram = Counter(distance(demands[0], p) for p in demands)
    coeff = [1]
    for i in range(1, t):
        coeff = [a + orientations * i * b
                 for a, b in zip(coeff + [0], [0] + coeff)]
    assert histogram == Counter(dict(enumerate(coeff)))
    if t >= 2:
        assert (histogram[1] == t * (t-1) // 2) == (orientations == 1)
    for k in range(2*t + 1):
        m = min(t, k // 2 + 1)
        sizes = Counter(p[:t-m] for p in demands)
        assert set(sizes.values()) == {count(m)}
        assert max(prod(map(count, v)) for v in partitions(t)
                   if 2 * (t - len(v)) <= k) == count(m)


def output(p, active):
    """Bell pairs on selected left endpoints, zero on remaining users."""
    t = len(p)
    amp = np.zeros((2**t, 2**t))
    for bits in range(2**len(active)):
        x = sum(((bits >> j) & 1) << i for j, i in enumerate(active))
        y = sum(((bits >> j) & 1) << p[i] for j, i in enumerate(active))
        amp[x, y] = 2**(-len(active) / 2)
    return amp.ravel()


def check_states(t):
    m = t // 2
    scores, vectors = [], []
    for p in permutations(range(t)):
        target = output(p, range(t))
        vectors.append(target)
        # The mask includes all partners of the first m left users.
        assert abs(abs(target @ output(p, range(m)))**2 - 2**(m-t)) < 1e-12
        # A fixed subset on each side may leave every retained edge broken.
        inside = [i for i in range(m) if p[i] < m]
        scores.append(abs(target @ output(p, inside))**2)
    assert abs(min(scores) - 2**(-t)) < 1e-12
    mat = np.array(vectors)
    norm = np.linalg.eigvalsh(mat @ mat.T)[-1]
    assert abs(norm / factorial(t) - (t+1) * 2**(-t)) < 1e-10
    for length in range(1, t+1):
        shifts = np.array([output(tuple((i+j) % t for j in range(t)), range(t))
                           for i in range(length)])
        norm = np.linalg.eigvalsh(shifts @ shifts.T)[-1]
        assert norm / length <= 1 / length + 2**(length-1-t) + 1e-12
    # Uniform prefix labels. Send the label with probability 1/2.
    n = factorial(t) // factorial(m)
    joint = np.zeros((n, n+1))
    joint[:, 0] = 1 / (2*n)
    joint[:, 1:] = np.eye(n) / (2*n)
    independent = np.outer(joint.sum(axis=1), joint.sum(axis=0))
    mask = joint > 0
    info = np.sum(joint[mask] * np.log2(joint[mask] / independent[mask]))
    assert abs(info - 0.5 * log2(n)) < 1e-12
    assert info < log2(n+1)


if __name__ == "__main__":
    for case, limit in [(1, 7), (2, 6)]:
        for pairs in range(1, limit+1):
            check_counts(case, pairs)
    for pairs in range(2, 6):
        check_states(pairs)
    print("PASS: both distance polynomials, prefix cells and component maxima.")
    print("PASS: Bell outputs, crossing controls, shift bounds and advice erasure.")
