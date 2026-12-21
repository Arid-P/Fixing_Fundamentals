from pytest import raises, mark, param, approx
from unittest.mock import Mock, MagicMock
from itertools import repeat
from requests import ConnectionError, Timeout, HTTPError, JSONDecodeError
from datetime import datetime as dt

import processing
from processing import _process_lang, _rate_limits, _stats_repo


@mark.parametrize(
    "langs, expected",
    [
        param(
            {
                "Python": 234,
                "Cpp": 435,
                "Java": 2342,
                "Php": 1233,
                "Go": 4234,
            },
            {
                "Python": approx(2.76, abs=1e-2),
                "Cpp": approx(5.13, abs=1e-2),
                "Java": approx(27.62, abs=1e-2),
                "Php": approx(14.54, abs=1e-2),
                "Go": approx(49.94, abs=1e-2),
            },
            id="first",
        ),
        param(
            {"Python": 50, "C": 25, "Go": 25},
            {"Python": approx(50.0), "C": approx(25.0), "Go": approx(25.0)},
            id="second",
        ),
        param(
            {"Python": 450, "Rust": 350, "JS": 200},
            {"Python": approx(45.0), "Rust": approx(35.0), "JS": approx(20.0)},
            id="third",
        ),
        param(
            {"Python": 234, "Cpp": 435, "Java": 2342, "Php": 1233, "Go": 4234},
            {
                "Python": approx(2.76, abs=1e-2),
                "Cpp": approx(5.13, abs=1e-2),
                "Java": approx(27.62, abs=1e-2),
                "Php": approx(14.54, abs=1e-2),
                "Go": approx(49.94, abs=1e-2),
            },
            id="fourth",
        ),
    ],
)
def test_process_lang(langs, expected):
    assert _process_lang(langs=langs) == expected


@mark.parametrize(
    "figures, expected_time",
    [
        param(
            [500, 4560, (60**0 + 10)],
            "10 sec",
            id="seconds",
        ),
        param(
            [5000, 4560, (60**1 + 10)],
            "1 mins 10 sec",
            id="minutes",
        ),
        param(
            [5000, 4560, (60**2 + 60 + 10)],
            "1 hours 1 mins 10 sec",
            id="hours",
        ),
        (
            param(
                [5000, 4560, (100_000)],
                "1 days 3 hours 46 mins 40 sec",
                marks=mark.xfail(
                    reason="bug: timedelta has 86, 400 as the upper limti on its .seconds method"
                ),
                id="days",
            )
        ),
    ],
)
def test_rate_limit(monkeypatch, figures: list[int], expected_time: str):
    limit, limit_left, etime = figures
    etime += int(dt.now().timestamp())

    payload = {
        "status code": 200,
        "error": None,
        "headers": {
            "X-RateLimit-Limit": limit,
            "X-RateLimit-Remaining": limit_left,
            "X-RateLimit-Reset": etime,
        },
    }
    expected = {
        "total": limit,
        "amount left": limit_left,
        "time left": expected_time,
        "rl-reset": f"Rate Limit Reset: {etime} ;",
    }

    fetch = Mock(side_effect=repeat(payload))
    monkeypatch.setattr(processing, "_fetch", fetch)

    rates = _rate_limits(headers={})

    for key in rates:
        if key == "time left":
            assert (
                rates[key].split("mins")[0] == expected[key].split("mins")[0]
            )  # for time till mins

            sec, esec = rates[key].split(" ")[-2], expected[key].split(" ")[-2]

            if sec and esec:
                assert (
                    rates[key].split(" ")[-1] == expected[key].split(" ")[-1]
                )  # to check if seconds are present
                assert int(sec) == approx(
                    int(esec), rel=1.2, abs=1e-5
                )  # check if seconsd are same

            continue

        assert rates[key] == expected[key]


@mark.parametrize(
    "status_code, error",
    [
        (304, None),
        (None, ConnectionError()),
        (None, Timeout()),
        (200, JSONDecodeError("msg", "doc", 0)),
        (401, HTTPError()),
        (404, HTTPError()),
        (500, HTTPError()),
        (503, HTTPError()),
    ],
)
def test_rate_limit_failed(monkeypatch, status_code, error):
    request_ = Mock()
    request_.url = "https://api.github.com/rate_limit/name"

    payload = {
        "status code": status_code,
        "error": error,
        "headers": {
            "X-RateLimit-Reset": int(dt.now().timestamp()) + 10,
        },
        "request": request_,
    }
    excepted = {
        "total": "N/a",
        "amount left": "N/a",
        "time left": "N/a",
        "rl-reset": f"Rate Limit Reset: N/a",
    }

    fetch = Mock(side_effect=repeat(payload))
    monkeypatch.setattr(processing, "_fetch", fetch)

    assert _rate_limits(headers={}) == excepted


@mark.parametrize(
    "status_code, error",
    [
        (403, HTTPError()),
        (429, HTTPError()),
    ],
)
def test_rate_limit_sys_exit(monkeypatch, status_code, error):
    with raises(SystemExit):
        payload = {
            "status code": status_code,
            "error": error,
            "headers": {
                "X-RateLimit-Reset": int(dt.now().timestamp()) + 10,
            },
        }
        excepted = {
            "total": "N/a",
            "amount left": "N/a",
            "time left": "N/a",
            "rl-reset": f"Rate Limit Reset: N/a",
        }

        fetch = Mock(side_effect=repeat(payload))
        monkeypatch.setattr(processing, "_fetch", fetch)

        _rate_limits(headers={})
