# Lab 12 Viva Answers: Replay Defense

> Study tip: put these in your own words and be ready to give a one-line example from the lab.

## Official viva questions

**Q1. Does a nonce authenticate a sender?**
No. A nonce only stops an instruction from being reused (it makes each instruction valid once, in
order). It does not prove who sent it. A digital signature or other verified identity is still needed.
*Lab example:* nonce 0 for Alice is accepted once; anyone who can send "Alice, nonce 1" would still
pass the nonce check if there were no signature.

**Q2. Replay vs double-spend?**
A **replay** re-sends a previously accepted instruction. A **double-spend** tries to spend the same
value in two conflicting transactions.
*Lab example:* sending the same Alice→Bob 40 instruction again is a replay.

**Q3. Why not just hash against phishing?**
A hash gives data integrity only. It does not protect key secrecy, prove user intent, or stop social
engineering. A user can be tricked into approving a valid, correctly hashed but malicious request.

## Extra questions you may be asked

**Q4. Why does the safer ledger reject unknown accounts?**
Without the check, a typo or an attacker-chosen name could cause a crash or create a phantom account,
and funds could be lost or misdirected. Rejecting unknown accounts keeps state valid.

**Q5. Why are all checks done before changing balances?**
A rejected transaction must not partially change state. Checking everything first means a failure
leaves balances and nonces untouched (Alice 60, Bob 40 after the Mallory rejection).

**Q6. Why must the nonce increase only after a successful transfer?**
If it increased on failure, a rejected request could burn the sender's nonce and block later valid
transfers. Incrementing last keeps the counter in step with accepted transactions.

**Q7. Why does the unsafe ledger end with Alice 20 and Bob 80?**
It checks only the balance, so both identical 40-unit transfers succeed: 100 - 40 - 40 = 20 and
0 + 40 + 40 = 80.

**Q8. What else do real blockchains use against replay?**
Digital signatures, chain IDs (so a transaction valid on one chain cannot be replayed on another),
account nonces, secure key management and careful validation.

**Q9. What does this toy model NOT protect against?**
Forged senders (no signatures), key theft, phishing, concurrent updates (race conditions) and
cross-chain replay.
