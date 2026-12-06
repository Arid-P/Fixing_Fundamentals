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

## M03.03 — `@pytest.fixture`, Scopes, `yield` Teardown & `conftest.py`
- **The Mental Model:** A `@pytest.fixture` is a per-test factory: every test that asks for `wallet` by parameter name gets its own freshly built `Wallet`, and `yield` puts a guaranteed cleanup hook (`wallet.close()`) right after the test finishes—pass or fail.
- **How it Works:**
  1. Declare `@pytest.fixture def wallet(): ...` and pass `wallet` as a parameter to `def test_x(wallet):` (`pytest` injects it automatically without calling `wallet()`).
  2. Default `scope="function"` creates a new object per test; `"module"` or `"session"` shares one instance across a file or entire run (safe only for immutable/read-only data).
  3. Replacing `return` with `yield` runs setup before `yield` and teardown after `yield`—even if the test raises `AssertionError`.
  4. Fixtures in `tests/conftest.py` are auto-discovered across all test files in `tests/` with no `import`.
- **Ari's Code:**
  ```python
  @pytest.fixture
  def wallet():
      wallet = Wallet("Ari", 100)
      yield wallet
      wallet.close()
  ```
- **Common Pitfalls:**
  - Sharing a module-level mutable object or setting `scope="module"` on a mutable `Wallet`: `test_deposit` mutates balance to `150`, causing `test_withdraw` to see `120.0 == 70` instead of `70`.

## M03.04 — `@pytest.mark.parametrize`, `pytest.param`, Stacked Parametrize & Stateful Invariants
- **The Mental Model:** `@pytest.mark.parametrize` turns one test function into a table-driven suite where every row is an isolated test case; stacking two `parametrize` decorators multiplies them into a Cartesian grid (`M × N`).
- **How it Works:**
  1. `@pytest.mark.parametrize("amount, balance", [pytest.param(30, 130, id="thirty"), ...])` runs each row independently—if row 2 fails, rows 3+ still run.
  2. Combine fixtures + `parametrize` by keeping the fixture name *only* in `def test_deposits(wallet, amount, balance):`, never inside `@pytest.mark.parametrize(...)`.
  3. For stateful classes (`Wallet`), test constructor guards, history order, defensive copies (`wallet.history` mutation doesn't leak), and **error invariants** (failed `withdraw`/`transfer_to` leaves balances and histories unchanged).
- **Ari's Code:**
  ```python
  @pytest.mark.parametrize("amount", [20, 40, 50, 69, 73])
  @pytest.mark.parametrize("b_balance", [234, 42, 546, 654])
  def test_transfer(wallet, amount: int, b_balance: int):
      others = Wallet("B", b_balance)
      wallet.transfer_to(others, amount)
      assert wallet.balance == (100 - amount)
      assert others.balance == (b_balance + amount)
  ```
- **Common Pitfalls:**
  - Trying to pass the fixture object inside `@pytest.mark.parametrize("wallet, amount", ...)` (fixtures are injected by `def test_...` parameter name, not listed in `parametrize`).
  - Checking `pytest.raises(...)` on a stateful method without asserting afterward that `balance` and `history` stayed intact.

## M03.05 — `monkeypatch` (Attributes, Env Vars & Auto-Teardown)
- **The Mental Model:** `monkeypatch` is a temporary stage-prop swap: it replaces a function, attribute, dict key, or environment variable for a single test and automatically puts the real one back when the test ends.
- **How it Works:**
  1. `monkeypatch.setattr(target_obj, "attr", fake)` swaps `target_obj.attr` (must pass a callable if the code calls `attr()`, not a single pre-evaluated value).
  2. **Patch where looked up, not where defined:** `from time import sleep` binds `sleep` in `module_c`'s namespace, so patch `monkeypatch.setattr(module_c, "sleep", fake)` rather than `time.sleep`.
  3. `monkeypatch.setenv("K", "v")` / `monkeypatch.delenv("K", raising=False)` / `monkeypatch.setitem(d, k, v)` isolate env/config changes per test.
- **Ari's Code:**
  ```python
  def test_stopwatch(stopwatch, monkeypatch):
      times = iter([0.0, 1.0, 2.0, 4.0, 7.0, 13.0, 20.0])
      monkeypatch.setattr(time, "monotonic", lambda: next(times))
      stopwatch.start()
      assert stopwatch.elapsed() == 1.0
  ```
- **Common Pitfalls:**
  - Passing `next(times)` instead of `lambda: next(times)` (`TypeError: 'float' object is not callable`).
  - Passing a string `"module_c"` instead of the imported module object to `monkeypatch.setattr(module_c, "sleep", ...)`.
  - Patching `time.sleep` when the target module used `from time import sleep` (causes real 3s sleep instead of 0.04ms).

## M03.07 — `unittest.mock` (`Mock`, `MagicMock`, `side_effect`, `spec=`)
- **The Mental Model:** `Mock` is a programmable stunt double that returns or raises whatever you configure and records every call made to it.
- **How it Works:**
  1. `Mock(return_value=x)` returns `x` on every call; `MagicMock` adds dunder protocols (`__len__`, `__enter__`).
  2. `side_effect` accepts a list (pops one item per call; raises exceptions in the list), a single exception, or a callable (e.g., advancing a fake clock).
  3. Inspect `call_count`, `assert_called_once_with(...)`, and `call_args_list`. Pass `spec=real_fn` so misspelled assertions like `assret_called_once()` raise `AttributeError` instead of passing silently.
- **Ari's Code:**
  ```python
  monkeypatch.setattr(module_c, "sleep", lambda x: 10)
  wait = Mock(side_effect=[ConnectionError, ConnectionError, 10])
  ```
- **Common Pitfalls:**
  - Plain `Mock()` silently accepts typos on assertion methods unless `spec=` is set.
  - Using `Mock()` when code calls `len(obj)` or `with obj:` (`MagicMock()` is required).
