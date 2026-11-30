"""Lab 12 - Part 1: the INTENTIONALLY UNSAFE ledger (replay is possible)."""


class BadLedger:
    def __init__(self):
        self.balances = {'Alice': 100, 'Bob': 0}

    def transfer(self, sender, recipient, amount):
        # Only checks the balance. Nothing remembers that this exact
        # instruction was already processed, so it can be repeated.
        if self.balances[sender] < amount:
            raise ValueError('insufficient')
        self.balances[sender] -= amount
        self.balances[recipient] += amount


if __name__ == "__main__":
    bad = BadLedger()
    bad.transfer('Alice', 'Bob', 40)
    bad.transfer('Alice', 'Bob', 40)   # the "replayed" duplicate
    print('UNSAFE ledger after duplicate instruction:', bad.balances)
    assert bad.balances == {'Alice': 20, 'Bob': 80}
    print('Replay worked: Alice lost 80 instead of 40.')
