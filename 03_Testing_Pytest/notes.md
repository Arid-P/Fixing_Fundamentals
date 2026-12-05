# Milestone 03: Study Notes (Exportable to NotebookLM / Notewise)

## M03.01 — `pytest` Discovery, CLI Execution, Diffs & `pythonpath`
- **The Mental Model:** `pytest` is a two-stage scanner: first it walks `testpaths` looking for `test_*.py` / `*_test.py` files and `test_*` functions; then it filters that list with `-k` and runs each selected test, rewriting `assert` statements so failures print live operand values instead of a blank `AssertionError`.
- **How it Works:**
  1. `pyproject.toml` configures `testpaths = ["tests"]` and `pythonpath = ["src", "src/03_testing_pytest", ...]` under `[tool.pytest.ini_options]`, eliminating `sys.path.insert(...)` hacks in test files (and letting tests write `from practice.module_a import ...` even though `03_testing_pytest` starts with a digit).
  2. `uv run pytest` runs inside the project `.venv`: `-v` shows per-test `PASSED`/`FAILED`, `-q` compacts output, `-x` stops on the first failure, and `-k "<expr>"` filters collected tests by name.
  3. Exit codes: `0` = all selected tests passed, `1` = failure, `5` = zero tests selected/collected.
- **Ari's Code:**
  ```python
  from practice.module_a import clamp, is_even, require_positive_int, split_bill

  def test_clamp_basic():
      assert clamp(5, 0, 10) == 5
      assert clamp(-3, 0, 10) == 0
      assert clamp(13, 0, 10) == 10
  ```
- **Common Pitfalls:**
  - Naming a test function without `test_` (e.g., `check_ignored`) causes `pytest` to silently skip it during collection.
  - Omitting a path on `uv run pytest -k "nonexistent"` still collects `tests/` via `testpaths`, then deselects everything (`1 deselected / 0 selected`) and exits with `5`.

## M03.02 — `assert` Introspection, `pytest.raises`, `SystemExit` & `pytest.approx`
- **The Mental Model:** `with pytest.raises(ExcType):` is a tripwire — the test passes only if the block trips `ExcType`. `pytest.approx(x)` is a caliper with tolerance (`rel=1e-6`, `abs=1e-12`) for binary floats that cannot represent base-10 fractions exactly.
- **How it Works:**
  1. `pytest` rewrites `assert a == b` to show `E  + where ... = fn(...)` on failure.
  2. `bool` subclasses `int` (`isinstance(True, int)` is `True`), so `is_even` checks `isinstance(n, bool)` first to reject booleans with `TypeError`.
  3. `with pytest.raises(ExcType, match=r"...")` uses `re.search` on `str(exc)`. Control exits the `with` block immediately when the exception is raised.
  4. `SystemExit` inherits from `BaseException` (not `Exception`); capture `as exc_info` and assert `exc_info.value.code == 2` *after* the `with` block.
  5. `pytest.approx(expected)` passes when `abs(actual - expected) <= max(rel * abs(expected), abs)` (needed when `expected == 0.0` so `rel * 0.0` doesn't demand `0.0`).
- **Ari's Code:**
  ```python
  def test_clamp_invalid_range_with_match():
      with pytest.raises(ValueError, match=r"low \(10\) must be <= high \(0\)"):
          assert clamp(5, 10, 0) == 5

  def test_requires_positive_int_exit_with_code2():
      with pytest.raises(SystemExit) as exc_info:
          assert require_positive_int("0")
      assert exc_info.value.code == 2

  def test_split_bill():
      assert split_bill(100, 3, 13.9) == pytest.approx(37.966666667)
  ```
- **Common Pitfalls:**
  - Putting multiple calls inside one `with pytest.raises(...)` block: the first exception exits the `with` block and silently skips every call below it.
  - Passing unescaped `(` `)` in `match="low (10)..."` (treated as regex groups) or `"\("` in a non-raw string (`SyntaxWarning`). Use raw strings `r"\(10\)"`.
  - Using `==` on binary float math (`385.00000000000006 == 385` or `0.1 + 0.2 == 0.3`).
