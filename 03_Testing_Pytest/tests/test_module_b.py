import pytest

from practice.module_b import Wallet

"""
wallet = Wallet("Ari", 100)

def test_deposit():
    wallet.deposit(50)
    assert wallet.balance == 150

def test_withdraw ():
    wallet.withdraw(30)
    assert wallet.balance == 70
"""


@pytest.mark.parametrize("owner", ["Ari", "SHiv", "Shau", "Shruti"])
@pytest.mark.parametrize("balance", [50, 67.69, 123.03, 3454.234])
def test_wallet_init(owner: str, balance: float):
    wallet = Wallet(owner=owner, balance=balance)

    assert wallet.owner == owner
    assert wallet.balance == balance


def test_wallet_init_failure():
    with pytest.raises(ValueError, match=r"owner must be a non-empty string"):
        assert Wallet("", 10)  # Empty owner

    # with pytest.raises(ValueError, match=r"initial balance must be >= 0"):
    #     assert Wallet("A", 0)  # No balance

    with pytest.raises(ValueError, match=r"initial balance must be >= 0"):
        assert Wallet("A", -3.0)  # Negaive balance


@pytest.fixture
def wallet():
    wallet = Wallet("Ari", 100)
    yield wallet

    wallet.close()
    # print("TEARDOWN CLOSED:", wallet.is_closed)


@pytest.mark.parametrize("amount", [1.0, 2.0, 3.0, 0.40, 50.0, 230.8])
def test_deposit(wallet, amount: float):
    wallet.deposit(amount=amount)
    assert wallet.balance == (100 + amount)


def test_deposit_failure(wallet):
    with pytest.raises(ValueError, match=r"deposit amount must be > 0"):
        assert wallet.deposit(-10.9)

    with pytest.raises(RuntimeError, match=r"wallet is closed"):
        wallet.close()
        assert wallet.deposit(100)


@pytest.mark.parametrize("amount", [1.0, 2.0, 3.0, 0.40, 50.0, 20.8, 56.2])
def test_withdraw(wallet, amount: float):
    wallet.withdraw(amount=amount)
    assert wallet.balance == (100 - amount)


def test_withdraw_failure(wallet):
    with pytest.raises(ValueError, match=r"withdraw amount must be > 0"):
        assert wallet.withdraw(-10.9)
    assert wallet.balance == 100

    with pytest.raises(ValueError, match=r"insufficient funds"):
        assert wallet.withdraw(500.0)
    assert wallet.balance == 100

    with pytest.raises(RuntimeError, match=r"wallet is closed"):
        wallet.close()
        assert wallet.withdraw(100)
    assert wallet.balance == 100


@pytest.mark.parametrize("amount", [20, 40, 50, 69, 73])
@pytest.mark.parametrize("b_balance", [234, 42, 546, 654])
def test_transfer(wallet, amount: int, b_balance: int):
    others = Wallet("B", b_balance)
    wallet.transfer_to(others, amount)

    assert wallet.balance == (100 - amount)
    assert others.balance == (b_balance + amount)


@pytest.mark.parametrize("amount", [20, 40, 50, 69, 73])
def test_transfer_failure(wallet, amount: int):
    others = Wallet("B", 200)

    with pytest.raises(ValueError, match=r"cannot transfer to self"):
        wallet.transfer_to(wallet, amount)
    assert wallet.balance == 100

    with pytest.raises(RuntimeError, match=r"wallet is closed"):
        others.close()
        wallet.transfer_to(others, amount)
    assert others.balance == 200

    with pytest.raises(RuntimeError, match=r"wallet is closed"):
        wallet.close()
        wallet.transfer_to(others, amount)
    assert wallet.balance == 100

def test_close(wallet):
    wallet.close()
    assert wallet.is_closed


@pytest.mark.parametrize("amount", [10.0, 34.7, 127.86, 3465.65])
def test_deposit_history(wallet, amount):
    wallet.deposit(amount=amount)

    assert len(wallet.history) == 1
    assert wallet.history[0] == f"deposit:{amount}"


@pytest.mark.parametrize("amount", [10.0, 34.7, 12.35, 99.34])
def test_withdraw_history(wallet, amount):
    wallet.withdraw(amount=amount)

    assert len(wallet.history) == 1
    assert wallet.history[0] == f"withdraw:{amount}"


@pytest.mark.parametrize("deposit_amount", [8.564, 13.54, 19, 12, 32.5, 456, 234])
@pytest.mark.parametrize(
    "withdraw_amount",
    [20.4, 36, 50, 77.69],
)
def test_deposit_withdraw_history(wallet, deposit_amount, withdraw_amount):
    wallet.deposit(deposit_amount)
    wallet.withdraw(withdraw_amount)
    wallet.withdraw(27.6)
    wallet.deposit(100)

    assert len(wallet.history) == 4
    assert wallet.history[0] == f"deposit:{deposit_amount}"
    assert wallet.history[1] == f"withdraw:{withdraw_amount}"
    assert wallet.history[2] == r"withdraw:27.6"
    assert wallet.history[3] == r"deposit:100"


@pytest.mark.parametrize("amount", [20, 40, 50, 69, 73])
def test_transfer_history(wallet, amount: int):
    other = Wallet("Shau", 350)
    wallet.transfer_to(other, amount)

    assert len(wallet.history) == 2
    assert len(other.history) == 2

    assert wallet.history[0] == f"withdraw:{amount}"
    assert other.history[0] == f"deposit:{amount}"

    assert wallet.history[1] == f"withdraw_transfer:{amount}"
    assert other.history[1] == f"deposit_transfer:{amount}"


def test_history_mutation(wallet):
    wallet.deposit(100)
    wallet.withdraw(150)
    wallet.deposit(300)
    wallet.transfer_to(Wallet("A", 200), 100)

    history_logs = wallet.history
    history_logs.append("withdraw:100")

    assert history_logs[-1] != wallet.history[-1]