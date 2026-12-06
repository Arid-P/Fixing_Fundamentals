# Milestone 03: Q&A and Verification Bank

Records atomic True/False verification statements, learner verbatim responses, grades (`Correct` / `Partial` / `Incorrect`), fresh retests, and cold-write evaluations across M3-1..M3-7.

---

## M3-1 Gate (`M03.01`–`M03.02`) — First Pass (11/11 Correct)

1. **Statement:** In a directory listed in `testpaths`, `pytest` automatically collects and runs a function named `check_clamp()` inside `test_module_a.py`, failing the suite if an `assert` inside it is `False`. *(Key: False)*
   - **Ari's verbatim answer:** `1. False (names wrong)`
   - **Grade:** `Correct`
2. **Statement:** When `uv run pytest -k "nonexistent"` matches zero tests, `pytest` exits with code `5` rather than `0`. *(Key: True)*
   - **Ari's verbatim answer:** `2. t`
   - **Grade:** `Correct`
3. **Statement:** Running `uv run pytest -x` stops the test session immediately after the first failing test without running the remaining tests. *(Key: True)*
   - **Ari's verbatim answer:** `3. t`
   - **Grade:** `Correct`
4. **Statement:** When `assert f(x) == 99` fails in `pytest`, `pytest` prints only `AssertionError` with no evaluated value for `f(x)` unless you pass `-vv`. *(Key: False)*
   - **Ari's verbatim answer:** `4. f`
   - **Grade:** `Correct`
5. **Statement:** Setting `pythonpath = ["src", "src/03_testing_pytest"]` in `[tool.pytest.ini_options]` lets tests import `from practice.module_a import clamp` without needing `sys.path.insert(...)` in the test file. *(Key: True)*
   - **Ari's verbatim answer:** `5. t`
   - **Grade:** `Correct`
6. **Statement:** `pytest` uses `assert` rewriting so standard Python `assert a == b` statements report evaluated left and right values on failure, without needing `unittest`-style `self.assertEqual(a, b)`. *(Key: True)*
   - **Ari's verbatim answer:** `6. t`
   - **Grade:** `Correct`
7. **Statement:** Because `bool` is a subclass of `int` in Python, `isinstance(False, int)` evaluates to `True`. *(Key: True)*
   - **Ari's verbatim answer:** `7. t`
   - **Grade:** `Correct`
8. **Statement:** Inside `with pytest.raises(ValueError, match="low (10)"):`, `pytest` checks plain substring equality, so unescaped parentheses `(` and `)` match literal parentheses in the exception message. *(Key: False)*
   - **Ari's verbatim answer:** `8. f`
   - **Grade:** `Correct`
9. **Statement:** If you place two function calls inside a single `with pytest.raises(TypeError):` block and the first call raises `TypeError`, the second call still executes to verify both inputs. *(Key: False)*
   - **Ari's verbatim answer:** `9. f`
   - **Grade:** `Correct`
10. **Statement:** `SystemExit` inherits from `BaseException` rather than `Exception`, and `with pytest.raises(SystemExit) as exc_info:` lets you assert `exc_info.value.code == 2` after the `with` block. *(Key: True)*
    - **Ari's verbatim answer:** `10. t`
    - **Grade:** `Correct`
11. **Statement:** `0.1 + 0.2 == 0.3` evaluates to `False` in Python due to binary floating-point representation, and `pytest.approx(0.3)` compares within a small relative/absolute tolerance instead of bit-exact equality. *(Key: True)*
    - **Ari's verbatim answer:** `11. t`
    - **Grade:** `Correct`

---

## M3-2 Gate (`M03.03`–`M03.04`) — First Pass (11/11 Correct)

- **Ari's raw verbatim reply:** `t, f, f, f, t    t, t, t, f, f    f`

1. **Statement:** Sharing a single module-level mutable `Wallet` across multiple tests can make a test pass when run alone with `-k` yet fail when the full file runs. *(Key: True)*
   - **Ari's verbatim answer:** `t`
   - **Grade:** `Correct`
2. **Statement:** To use a `@pytest.fixture` named `wallet` inside `test_deposit`, you must call `wallet()` inside the test body rather than declaring `wallet` as a test parameter. *(Key: False)*
   - **Ari's verbatim answer:** `f`
   - **Grade:** `Correct`
3. **Statement:** Changing `@pytest.fixture` to `@pytest.fixture(scope="module")` on a mutable `Wallet` fixture still gives every test function in the file a fresh `Wallet`. *(Key: False)*
   - **Ari's verbatim answer:** `f`
   - **Grade:** `Correct`
4. **Statement:** In a `yield` fixture, code written after `yield` is skipped if the test function fails with an `AssertionError`. *(Key: False)*
   - **Ari's verbatim answer:** `f`
   - **Grade:** `Correct`
5. **Statement:** Fixtures placed in `tests/conftest.py` are discovered automatically by `pytest` across test files in `tests/` without writing `import conftest`. *(Key: True)*
   - **Ari's verbatim answer:** `t`
   - **Grade:** `Correct`
6. **Statement:** Decorating a test with `@pytest.mark.parametrize("amount", [10, 20, 30])` causes `pytest` to collect and run 3 separate test items. *(Key: True)*
   - **Ari's verbatim answer:** `t`
   - **Grade:** `Correct`
7. **Statement:** If row 2 of a 4-row `@pytest.mark.parametrize` test fails an assertion, rows 3 and 4 still execute and report independently. *(Key: True)*
   - **Ari's verbatim answer:** `t`
   - **Grade:** `Correct`
8. **Statement:** Using `pytest.param(10, 110, id="ten")` attaches the label directly to that row, avoiding index misalignment if rows are added or reordered. *(Key: True)*
   - **Ari's verbatim answer:** `t`
   - **Grade:** `Correct`
9. **Statement:** To combine a fixture `wallet` with `@pytest.mark.parametrize`, you must include `"wallet"` in the `parametrize` string and pass `wallet` inside each tuple. *(Key: False)*
   - **Ari's verbatim answer:** `f`
   - **Grade:** `Correct`
10. **Statement:** Stacking `@pytest.mark.parametrize("a", [1, 2])` and `@pytest.mark.parametrize("b", [10, 20, 30])` on one test function produces `5` test runs (`2 + 3`). *(Key: False)*
    - **Ari's verbatim answer:** `f`
    - **Grade:** `Correct`
11. **Statement:** When testing a method that raises `ValueError` (such as `withdraw` with insufficient funds), verifying `pytest.raises(ValueError)` alone is enough without checking that `balance` and `history` remained unchanged. *(Key: False)*
    - **Ari's verbatim answer:** `f`
    - **Grade:** `Correct`

---

## M3-3 Gate (`M03.05`, `M03.07`) — First Pass (8/8 Correct)

- **Ari's raw verbatim reply:** `t, f, t, f, f,    t, t, f. Passes green`

1. **Statement:** Replacing `time.sleep` and `time.monotonic` with fakes during tests keeps the suite fast and deterministic rather than depending on real wall-clock timing. *(Key: True)*
   - **Ari's verbatim answer:** `t`
   - **Grade:** `Correct`
2. **Statement:** If `module_c.py` imports `from time import sleep`, calling `monkeypatch.setattr(time, "sleep", fake_sleep)` replaces the `sleep` function that `module_c` calls. *(Key: False)*
   - **Ari's verbatim answer:** `f`
   - **Grade:** `Correct`
3. **Statement:** Calling `monkeypatch.delenv("API_KEY")` without `raising=False` raises `KeyError` if `"API_KEY"` is not currently set in `os.environ`. *(Key: True)*
   - **Ari's verbatim answer:** `t`
   - **Grade:** `Correct`
4. **Statement:** Changes made with `monkeypatch.setattr` or `monkeypatch.setenv` persist into later tests unless you manually undo them at the end of the test. *(Key: False)*
   - **Ari's verbatim answer:** `f`
   - **Grade:** `Correct`
5. **Statement:** A plain `Mock()` implements dunder methods such as `__len__` and `__enter__` out of the box, so `len(Mock())` works without using `MagicMock()`. *(Key: False)*
   - **Ari's verbatim answer:** `f`
   - **Grade:** `Correct`
6. **Statement:** Passing a list like `[TimeoutError("1"), "ok"]` to `Mock(side_effect=...)` causes the first call to raise `TimeoutError` and the second call to return `"ok"`. *(Key: True)*
   - **Ari's verbatim answer:** `t`
   - **Grade:** `Correct`
7. **Statement:** Using `Mock(spec=real_fn)` instead of a plain `Mock()` causes misspelled assertion calls like `mock.assret_called_once()` to raise `AttributeError` rather than passing silently. *(Key: True)*
   - **Ari's verbatim answer:** `t`
   - **Grade:** `Correct`
8. **Statement:** Checking only the return value of `retry_with_backoff(fn)` proves that `sleep` was called with exponential backoff delays (`1.0`, `2.0`, ...). *(Key: False)*
   - **Ari's verbatim answer:** `f`
   - **Grade:** `Correct`
