"""Lab 12 - Part 2: SaferLedger with per-sender nonce + unknown-account check."""


class SaferLedger:
    def __init__(self):
        self.balances = {'Alice': 100, 'Bob': 0}
        self.next_nonce = {'Alice': 0, 'Bob': 0}   # next allowed nonce per sender

    def transfer(self, sender, recipient, amount, nonce):
        # ALL checks happen first, so a rejected request changes nothing.
        if sender not in self.balances or recipient not in self.balances:
            raise ValueError('unknown account rejected')       # extension
        if amount <= 0:
            raise ValueError('invalid amount')
        if nonce != self.next_nonce[sender]:
            raise ValueError('nonce rejected')                  # replay defense
        if self.balances[sender] < amount:
            raise ValueError('insufficient')
        # State changes only after every check passed.
        self.balances[sender] -= amount
        self.balances[recipient] += amount
        self.next_nonce[sender] += 1


if __name__ == "__main__":
    good = SaferLedger()
    good.transfer('Alice', 'Bob', 40, nonce=0)       # valid, accepted

    try:
        good.transfer('Alice', 'Bob', 40, nonce=0)   # replay of nonce 0
    except ValueError as err:
        print('REPLAY REJECTED:', err)
    print('SAFER ledger after duplicate instruction:', good.balances)

    try:
        good.transfer('Alice', 'Mallory', 5, nonce=1)  # unknown recipient
    except ValueError as err:
        print('UNKNOWN RECIPIENT REJECTED:', err)
    else:
        raise AssertionError('Unknown account was accepted')

    assert good.balances == {'Alice': 60, 'Bob': 40}   # no partial mutation
    print('Balances unchanged after rejection:', good.balances)
