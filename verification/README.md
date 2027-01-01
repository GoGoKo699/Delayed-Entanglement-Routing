# Finite verification

Run from the root with Python 3.11+:

- `python -m pip install -r verification/requirements.txt`
- `python verification/verify_matching_memory.py`
- `python verification/verify_one_bit_advice.py`
- `python verification/verify_advice_rates.py`
- `python verification/check_navigation.py`

The deterministic script checks the Bell-algebra intersection, completed-component support rule for sampled matching families and all arrival subsets through eight users, explicit Bell-basis overlap matrices, the Pauli-orbit POVM normalization and the frontier fidelity on up to six released logical qubits. It also checks the all-demand Gram row sum and zero-memory fidelity at 2, 4, 6 and 8 users.

Expected output from the main script:

> PASS: 144 matching-pair algebra intersections; 6800 family/arrival-subset checks; 17 explicit Bell-basis overlap matrices; 7 Pauli-orbit POVMs and frontier fidelities.

> PASS: all-matchings Gram row-sum and zero-memory frontier at n=2,4,6,8.

The script uses a fixed random seed where it samples larger matching families. Numerical matrix checks use floating-point tolerances; the integer-label algebra and component checks are exact. The finite suite is corroboration of important ingredients, not an exhaustive test of all instruments or a proof of the lower bounds. The [analytic proof of the memory law](../science/memory-law.md) and [fidelity frontier](../science/fidelity-frontier.md) establish the general claims.

The advice-specific script checks six canonical Gram vectors, fifteen full Bell-label overlap matrices (including syndrome zeros), all 32 partitions and their bound tables, explicit four-target logical factorization, the completeness of the residual Pauli orbit, and the analytical upper-bound margins. It reports attained fidelity 0.711294492161, unrestricted upper 0.730589304552, and strict exclusion of the singleton and mixed triple classes. These are corroborations of the [advice construction](../science/one-bit-advice.md) and [analytical converses](../science/advice-converses.md), not a global numerical optimization or a new upper-bound proof.

The navigation check verifies local links and the milestone identifier count; it is not a hosted rendering check, a proof audit, or an external link checker.

## Advice rates

The [advice-rate checks](verify_advice_rates.py) generate bipartite requests through seven pairs and unrestricted requests through six. They count alternating components directly and compare every prefix cell with the largest allowable component product for every qubit cap. At six pairs, unrestricted matchings have 30 distance-one neighbors. Using the bipartite count gives only 15.

Through five bipartite pairs the script builds actual Bell vectors, checks cyclic-shift Gram bounds and compares a paid closed set with an arbitrary fixed set. For four pairs with two selected pairs, the former scores 1/4. With a fixed choice of two users on each side, the tested procedure can fall to 1/16. The script also computes mutual information from the joint law of a prefix and its erased version. Expect two PASS lines. These checks corroborate the finite ingredients of the [asymptotic proof](../science/advice-rates.md).

## How valuable is a partial hint about either of two future matchings?

From the project root run `python3 verification/check_binary_advice.py` with assertions enabled. Expect `OK` on the final line. The [derivation](../science/binary-advice.md) explains the finite example and its limits.
