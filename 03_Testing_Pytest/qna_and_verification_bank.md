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
