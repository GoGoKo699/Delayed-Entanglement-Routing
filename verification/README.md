# Finite verification

Run from the root with Python 3.11+:

```bash
python -m pip install -r verification/requirements.txt
python verification/verify_matching_memory.py
python verification/check_navigation.py
```

The deterministic script checks the Bell-algebra intersection, completed-component support rule for sampled matching families and all arrival subsets through eight users, explicit Bell-basis overlap matrices, the Pauli-orbit POVM normalization and the frontier fidelity on up to six released logical qubits. It also checks the all-demand Gram row sum and zero-memory fidelity at 2, 4, 6 and 8 users.

Expected output from the main script:

```text
PASS: 144 matching-pair algebra intersections; 6800 family/arrival-subset checks; 17 explicit Bell-basis overlap matrices; 7 Pauli-orbit POVMs and frontier fidelities.
PASS: all-matchings Gram row-sum and zero-memory frontier at n=2,4,6,8.
```

The script uses a fixed random seed where it samples larger matching families. Numerical matrix checks use floating-point tolerances; the integer-label algebra and component checks are exact. The finite suite is corroboration of important ingredients, not an exhaustive test of all instruments or a proof of the lower bounds. The [analytic proof of the memory law](../science/memory-law.md) and [fidelity frontier](../science/fidelity-frontier.md) establish the general claims.

The navigation check verifies local links and the milestone identifier count; it is not a hosted rendering check, a proof audit, or an external link checker.
