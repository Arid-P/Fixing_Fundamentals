"""Practice module C: timer, env config, and retry/backoff for M3-3 (M03.05, M03.07)."""

import os
import time
from time import sleep
from typing import Callable, TypeVar

T = TypeVar("T")


def get_timeout(default: float = 5.0) -> float:
    """Read REQUEST_TIMEOUT from os.environ (falls back to default if unset)."""
    raw = os.environ.get("REQUEST_TIMEOUT")
    if raw is None:
        return default

    value = float(raw)
    if value <= 0:
        raise ValueError("REQUEST_TIMEOUT must be > 0")

    return value


class Stopwatch:
    """Simple elapsed-time tracker using time.monotonic()."""

    def __init__(self) -> None:
        self._start: float | None = None

    def start(self) -> None:
        self._start = time.monotonic()

    def elapsed(self) -> float:
        if self._start is None:
            raise RuntimeError("stopwatch has not been started")

        return time.monotonic() - self._start


def retry_with_backoff(
    fn: Callable[[], T],
    max_attempts: int = 3,
    base_delay: float = 1.0,
    retry_on: tuple[type[BaseException], ...] = (TimeoutError, ConnectionError),
) -> T:
    """Call fn(), retrying on retry_on exceptions with exponential backoff."""
    if max_attempts < 1:
        raise ValueError("max_attempts must be >= 1")
    if base_delay < 0:
        raise ValueError("base_delay must be >= 0")

    for attempt in range(max_attempts):
        try:
            return fn()
        except retry_on:
            if attempt == max_attempts - 1:
                raise

            sleep(base_delay * (2**attempt))

    raise AssertionError("unreachable")
