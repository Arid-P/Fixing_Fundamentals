import pytest

from practice.module_a import clamp, is_even, require_positive_int, split_bill


# Testing clamp
def test_clamp_basic():
    # inside range
    assert clamp(5, 0, 10) == 5

    # out of range
    assert clamp(-3, 0, 10) == 0
    assert clamp(13, 0, 10) == 10

    # at range
    assert clamp(5, 3, 3) == 3


def test_clamp_invalid_range():
    with pytest.raises(ValueError):
        assert clamp(5, 10, 0) == 5


def test_clamp_invalid_range_with_match():
    with pytest.raises(ValueError, match=r"low \(10\) must be <= high \(0\)"):
        assert clamp(5, 10, 0) == 5


# Testing is_even
def test_is_even():
    assert is_even(20)
    assert is_even(0)
    assert is_even(-20)

    assert is_even(3) == False
    assert is_even(-3) == False
    assert is_even(1) == False


def test_is_even_reject_non_int_and_bool():
    with pytest.raises(TypeError):
        assert is_even(True)

    with pytest.raises(TypeError):
        assert is_even(False)

    with pytest.raises(TypeError):
        assert is_even(2.0)  # type: ignore

    with pytest.raises(TypeError):
        assert is_even("2")  # type: ignore


# Testing require_positive_int
def test_require_positive_int():
    assert require_positive_int("1") == 1
    assert require_positive_int("5") == 5
    assert require_positive_int("10") == 10
    assert require_positive_int("20") == 20
    assert require_positive_int("2_00_000") == 2_00_000


def test_requires_positive_int_exit_with_code2():
    with pytest.raises(SystemExit) as exc_info:
        assert require_positive_int("0")
    assert exc_info.value.code == 2

    with pytest.raises(SystemExit) as exc_info:
        assert require_positive_int("-5")
    assert exc_info.value.code == 2

    with pytest.raises(SystemExit) as exc_info:
        assert require_positive_int("ab")
    assert exc_info.value.code == 2


# Testing split_bill
def test_split_bill():
    assert split_bill(100, 5, 5) == pytest.approx(21)
    assert split_bill(3500, 10, 10) == pytest.approx(385)
    assert split_bill(100, 3, 13.9) == pytest.approx(37.966666667)

    assert split_bill(100, 10, 0) == pytest.approx(10)
    assert split_bill(0, 10, 10) == pytest.approx(0)


def test_split_bill_reject_0_arguments():
    with pytest.raises(ValueError, match=r"people must be > 0"):
        assert split_bill(100, 0, 10)  # 0 people

    with pytest.raises(ValueError, match=r"people must be > 0"):
        assert split_bill(100, -5, 10)  # <0 people

    with pytest.raises(ValueError, match=r"total and tip_pct must be >= 0"):
        assert split_bill(-100, 10, 10)  # <0 total

    with pytest.raises(ValueError, match=r"total and tip_pct must be >= 0"):
        assert split_bill(100, 10, -5)  # <0 tip pct
