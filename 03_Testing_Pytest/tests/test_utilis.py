from pytest import raises, mark, param, approx
from unittest.mock import Mock, MagicMock
from itertools import cycle
from requests import ConnectionError, Timeout, HTTPError, JSONDecodeError
from datetime import datetime as dt

import builtins

import utilis
from utilis import int_valid, api_failure_handler


@mark.parametrize(
    "val, result",
    [
        ("10", 10),
        ("0", 0),
        ("-12", -12),
        ("23", 23),
        (20, 20),
        (-3, -3),
        ("1_000_000_000", 1_000_000_000),
    ],
)
def test_int_valid(val, result):
    assert int_valid(val) == result


@mark.parametrize("figures", [["eed", "asd"], ["assd", "sdff1", "er;S"]])
def test_int_valid_value_error(monkeypatch, figures: list[str | int | None]):

    input_ = Mock(side_effect=figures + (["None"] * (5 - len(figures))))
    monkeypatch.setattr(builtins, "input", input_)

    with raises(SystemExit):
        with raises(ValueError):
            int_valid(figures[0], tries=5)


@mark.parametrize(
    "rang, inps",
    [
        param(range(0, 1), [1, 3, 4, 45, 56]),
        param(range(0, 10), [12, 18, 34, 45, 56]),
    ],
)
def test_int_valid_index_error(monkeypatch, rang, inps):
    input_ = Mock(side_effect=inps + ([63] * (5 - len(inps))))
    monkeypatch.setattr(builtins, "input", input_)

    with raises(SystemExit):
        with raises(IndexError):
            int_valid(inps[0], num_range=rang, tries=5)


def test_int_valid_sys_exit(monkeypatch):
    with raises(SystemExit):
        int_valid(10, tries=0)

    monkeypatch.setattr(
        builtins, "input", Mock(side_effect=["asd", "asd", "sds", "sdf;3", "dsf3!3"])
    )
    with raises(SystemExit):
        int_valid("as", tries=4)
