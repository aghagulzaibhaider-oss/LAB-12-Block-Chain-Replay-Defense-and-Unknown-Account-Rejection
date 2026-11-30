# Lab 12: Replay Defense and Unknown-Account Rejection

**Course:** Introduction to Blockchain
**Name:** ____________  **Roll No:** ____________  **Date:** ____________

## Purpose
This lab demonstrates a **replay attack** in an offline toy ledger and how to defend against it.
A replay attack reuses a previously accepted instruction. The weak ledger accepts the same
Alice→Bob transfer twice. The safer ledger adds:

1. a **per-sender nonce**, so each instruction can be used only once, and
2. an **unknown-account check** (the required extension), so transfers to accounts that do not exist
   (for example "Mallory") are rejected.

This is a simulation only: no real network, money or keys are involved.

## Files
| File | Description |
|---|---|
| `solution.py` | Complete solution: `BadLedger`, `SaferLedger`, tests and asserts |
| `Lab12_Colab.ipynb` | Colab notebook running the lab step by step |
| `Viva_Answers.md` | Viva questions with model answers |
| `Lab12_Review_Checklist.xlsx` | Requirements checklist and result table |

## How to run
**Google Colab:** upload `solution.py`, then run in a cell:
```
!python solution.py
!python -m py_compile solution.py && echo "Compiled OK"
```
**Linux:**
```
python3 solution.py
python3 -m py_compile solution.py
```
Requires Python 3 only (no extra libraries).

## Expected output
```
UNSAFE ledger after duplicate instruction: {'Alice': 20, 'Bob': 80}
REPLAY REJECTED: nonce rejected
SAFER ledger after duplicate instruction: {'Alice': 60, 'Bob': 40}
UNKNOWN RECIPIENT REJECTED: unknown account rejected
PASS: a nonce stopped accidental/malicious replay in this toy model.
LIMITATION: real security additionally needs signatures, chain IDs, validation and operational controls.
Compiled OK
```

## How it works
| Step | What happens | Result |
|---|---|---|
| 1 | `BadLedger` only checks balance; Alice→Bob 40 sent twice | Alice 20, Bob 80 (replay works) |
| 2 | `SaferLedger` stores `next_nonce` per sender; nonce 0 accepted once | Alice 60, Bob 40 |
| 3 | Repeating nonce 0 | `nonce rejected` |
| 4 | Sender and recipient must exist in `balances` | Unknown accounts rejected |
| 5 | Transfer to Mallory with nonce 1 | `unknown account rejected` |
| 6 | All checks run before any state change | Balances unchanged after rejection |

## Extension
`SaferLedger` now checks that the sender and recipient are known accounts before any transfer, and
includes a negative test using Mallory. The existing nonce replay protection remains intact.

## Threat model
- **Attacker:** anyone replaying or altering a payment request
- **Asset:** toy account balances
- **Weakness:** missing nonce and receiver validation
- **Mitigation:** per-sender nonce, signature/identity verification, state validation

## Result table
| Test | Ledger | Result |
|---|---|---|
| Duplicate transfer of 40 | Unsafe | Replay accepted: Alice 20, Bob 80 |
| Repeat nonce=0 | Safer | Rejected ("nonce rejected"): Alice 60, Bob 40 |
| Transfer to Mallory | Safer | Rejected ("unknown account rejected"), balances unchanged |

## Limitations
A nonce stops replay but does not prove who sent a transaction. Real systems also need digital
signatures, chain/network identifiers, secure key management, correct contract logic,
concurrency-safe state updates and operational controls.
