import pytest
import time
from unittest.mock import Mock, call

import practice.module_c as module_c
from practice.module_c import get_timeout, Stopwatch, retry_with_backoff


def test_get_timeout(monkeypatch):
    assert get_timeout() == 5.0
    assert get_timeout(15.0) == 15.0

    monkeypatch.delenv("REQUEST_TIMEOUT", raising=False)
    assert get_timeout() == 5.0
    assert get_timeout(1.0) == 1.0

    monkeypatch.setenv("REQUEST_TIMEOUT", "10.0")
    assert get_timeout() == 10.0

    monkeypatch.delenv("REQUEST_TIMEOUT", raising=False)
    monkeypatch.setenv("REQUEST_TIMEOUT", "-10")
    with pytest.raises(ValueError, match=r"REQUEST_TIMEOUT must be > 0"):
        assert get_timeout() == -10

    monkeypatch.delenv("REQUEST_TIMEOUT", raising=False)
    monkeypatch.setenv("REQUEST_TIMEOUT", "ABCD")
    with pytest.raises(ValueError):
        assert get_timeout() == 5.0


@pytest.fixture
def stopwatch():
    return Stopwatch()


def test_stopwatch(stopwatch, monkeypatch):
    times = iter([0.0, 1.0, 2.0, 4.0, 7.0, 13.0, 20.0])
    monkeypatch.setattr(time, "monotonic", lambda: next(times))

    stopwatch.start()

    assert stopwatch.elapsed() == 1.0
    assert stopwatch.elapsed() == 2.0
    assert stopwatch.elapsed() == 4.0
    assert stopwatch.elapsed() == 7.0
    assert stopwatch.elapsed() == 13.0
    assert stopwatch.elapsed() == 20.0


def test_retry_failure(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr(module_c, "sleep", lambda x: 10)
    wait = Mock(side_effect=[ConnectionError, ConnectionError, 10])

    start = time.monotonic()
    assert retry_with_backoff(wait) == 10

