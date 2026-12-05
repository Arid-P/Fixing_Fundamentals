"""Practice module B: stateful class for M3-2 (M03.03-M03.04)."""


class Wallet:
    """Simple stateful wallet tracking balance, transaction history, and open/closed state."""

    def __init__(self, owner: str, balance: float = 0.0) -> None:
        if not owner or not owner.strip():
            raise ValueError("owner must be a non-empty string")

        if balance < 0:
            raise ValueError("initial balance must be >= 0")

        self.owner = owner.strip()
        self._balance = float(balance)
        self._history: list[str] = []
        self._closed = False

    @property
    def balance(self) -> float:
        return self._balance

    @property
    def is_closed(self) -> bool:
        return self._closed

    @property
    def history(self) -> list[str]:
        return list(self._history)

    def _require_open(self) -> None:
        if self._closed:
            raise RuntimeError("wallet is closed")

    def deposit(self, amount: float) -> float:
        self._require_open()

        if amount <= 0:
            raise ValueError("deposit amount must be > 0")

        self._balance += amount
        self._history.append(f"deposit:{amount}")

        return self._balance

    def withdraw(self, amount: float) -> float:
        self._require_open()

        if amount <= 0:
            raise ValueError("withdraw amount must be > 0")

        if amount > self._balance:
            raise ValueError("insufficient funds")

        self._balance -= amount
        self._history.append(f"withdraw:{amount}")

        return self._balance

    def transfer_to(self, other: "Wallet", amount: float) -> None:
        self._require_open()

        if other is self:
            raise ValueError("cannot transfer to self")

        other._require_open()

        self.withdraw(amount)
        other.deposit(amount)

        self._history.append(f"withdraw_transfer:{amount}")
        other._history.append(f"deposit_transfer:{amount}")

    def close(self) -> None:
        self._closed = True
