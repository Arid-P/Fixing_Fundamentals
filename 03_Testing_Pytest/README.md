# Milestone 03: Testing with pytest

## Goal
Write real, trustworthy tests with `pytest` — practice first on small modules, then test `gh_report` (with HTTP mocks, boundary tests, and red-then-green bug reproduction) as the capstone.

## What I built
- A simple `test_module_a.py` script that tests `module_.py`

## What actually clicked
### Basic Points
- **Naming:** Any file or `class` or function must start with `test_` for `pytest` to recognize it, i.e., `test_*.py` for files, `class Test*` for `class`, and `def test_*` for functions. The `class` must not have any `__init__` method.

- **`uv run pytest` vs bare `pytest`:** `uv run` runs the tests in the local environment. While `pytest` also runs with local environment if and only if setup is correct otherwise it fails or uses wrong environment.

- **`Exit Codes`:** These are codes that the testing exits with.  
    - `0`: All the *collected* tests passed
    - `1`: *At least* one of the collected test failed
    - `5`: *No test Collected*

- **`Flags`:** These provide with some extra utility and is used while running the command.  
    - `-v` (verbose): Shows each tests full `file::test_name PASSED/FAILED` line.  
    - `-q` (quiet): Strips the header/banner for compact output.
    - `-k "<expr>"`: Filters tests by substring/boolean expression.  
    - `-x`: Stops immediately on the first failure.
    - `-s`: It lets `print` show in the terminal.

- **`pythonpath` in the config file:** For me config file is the `pyproject.toml`. In there we define an array of paths which is assigned to `testpaths = [<paths>]` while `pythonpath` handles import. We do this for 2 reasons:
    1. So that if we don't provide any path while running `uv run pytest` it automatically finds the directory. 
    2. Importing files. It automatically appends the directories to `sys.path`. 

- **`assert` Changes:** `pytest` automatically rewrites the `AssertionError` from the default hard to read to a proper one, where the l-value and r-value both are displayed, and the exact line is displayed.

- **`bool`-is-`int` Trap:** `bool` is a subclass of `int`. So when we have to check that something is only a `int` we cannot simply use `isinstance(x, int)` as it lets `x=True` or `x=False` pass as well. So preferable use `isisntance(x, bool) or not instance(x, int)` to check for noninteger types.

- **`with pytest.raises(ExcType, match=...):`:** We use this when we want to check if some error raises or not. If the code inside `with` raises `ExcType` then `pytest.raises` catches it and the test PASSES. If the code inside with does NOT raise `ExcType` (finishes normally, or raises a different type) → the test FAILS (`DID NOT RAISE <class 'ExcType'>`). Here `match` is regex not `==`. For example:
    ```py
    with pytest.raises(ZeroDivisionError):
        _ = 1 / 0  # raises ZeroDivisionError -> PASSES

    with pytest.raises(ZeroDivisionError):
        _ = 1 / 2  # no error raised -> FAILS ("DID NOT RAISE")
    ```

- **`SystemExit` Error:** It occurs when you exit using `sys.exit(2)` (raising `SystemExit(2)`). This error is a subclass of `BaseException` not `Exception` (so `except Exception:` won't catch it). Now to check the error and the exit code we save the error in a variable then access it. For example:
    ```py
    with pytest.raises(SystemExit) as exc_info:
        some_cli_fn("bad")
    assert exc_info.value.code == 2
    ```

- **`pytest.approx`:** Base-10 decimals like 0.1 and 0.2 cannot be represented finitely in binary (IEEE 754 float), so 0.1 + 0.2 is 0.30000000000000004. Hence, we use `pytest.approx(expected)` to work around this. It should only for binary float results. Its parameters:
    - `rel` relative tolerance: fraction of the expected value, default 1e-6, i.e. 0.0001% of expected.
    - `abs` absolute tolerance: fixed floor, default 1e-12, regardless of how small expected is
    - Why both exist: When expected is `0.0`, `rel * 0.0` is `0.0` — without `abs=1e-12`, any tiny `1e-16` float noise around zero would fail.

### Handling Objects for Tests

- **Why testing on a shared object fails?:** A module-level object is shared by every test in the file. So mutations in one test can affect the other. Moreover, some test can fail depending upon the order in which thy are ran

- **`@pytest.fixture`:** To fix the above problem we have the `fixture` decorator. We decorate a factory function (a function that returns a fresh object every time it's called) with it, and it ensures hat every time a new and fresh object is returned. E.g.,
    ```py
    @pytest.fixture
    def fresh_list():
        return []  # creates a brand-new list every time it runs
    ```
    In it, we pass the object as the function's arguments
    ```py
    @pytest.fixture
    def wallet():
        return Wallet("Ari", 100)


    def test_deposit(wallet):
        wallet.deposit(50)
        assert wallet.balance == 150
    ```

- **`Fixture Scope`:** We have 4 scopes: `function`, every new function call creates new instance; `class`, every new class new instance, `module`, every new file; `session` once for the whole testing. We use them like `@pytest.fixture(scope="class")`. Larger scopes are only safe for **immutable/read-only objects**, using them on mutable objects results in the same problem we started with

- **`yield Fixtures`:** It is used for objects that require clean up (like handles, sessions, etc. with `.close`). The setup runs before the yield then `yield` comes and then `.close()`. We do this to make sure the resource is cleaned up even of the test fails. E.g.,
    ```py
    @pytest.fixture
    def temp_log():
        f = open("tmp.log", "w")
        yield f
        f.close()  # still runs even if the test fails
    ```

- **`conftest.py`:** When multiple test files share a single fixture, we put it in `tests/conftest.py`, and `pytest` discovers it automatically and injects it by parameter name without any `import` required. When a fixture is only for one file, keep it local in that file. 

### Data Driven Testing

- **`@pytest.mark.parametrize`:** It is used to run tests with custom data. We write something like `@pytest.mark.parametrize("parma1, ..., expected", [(...), (...), ...])`, and `pytest` automatically runs the test for every parameter but does not compare the result automatically so you have to pass the expected as a parameter as well. E.g.,
    ```py
    @pytest.mark.parametrize("n, m, expected", [
        (0.1, 0.2, pytest.approx(0.3)),
        (1.0, 2.0, pytest.approx(3.0)),
        (-4.0, -1.0, pytest.approx(-5.0))
    ])
    def test_sum(n, m, expected):
        assert n + m == expected
    ```
    The Output:
    ```txt
    tests/test_param.py::test_sum[0.1-0.2-expected0] PASSED         [ 33%]
    tests/test_param.py::test_sum[1.0-2.0-expected1] PASSED         [ 66%]
    tests/test_param.py::test_sum[-4.0--1.0-expected2] PASSED       [100%]
    ```
- **Why parametrize beats a for loop inside one test:** In a `for` loop, a failure on item 2 aborts the function so items 3–5 never run. With `parametrize`, each row is independent—if row 2 fails, rows 3–5 still execute and report individually.

- **`ids=["...", "...", ...]`:** We can provide an id/identifier to every parameter passed so that it is easier to identify the specific test case. E.g.
    ```py
    @mark.parametrize(
        "n, m, expected",
        [(0.1, 0.2, approx(0.3)), (1.0, 2.0, approx(3.0)), (-4.0, -1.0, approx(-5.0))],
        ids=["point_one", "one", "negative_four"]
    )
    def test_sum_id_basic(n, m, expected):
        assert n + m == expected
    ```
    The output is:
    ```txt
    tests/test_param.py::test_sum_id_basic[point_one] PASSED            [ 33%]
    tests/test_param.py::test_sum_id_basic[one] PASSED                  [ 41%]
    tests/test_param.py::test_sum_id_basic[negative_four] PASSED        [ 50%]
    ```

- **`pytest.param(...)`:** Now when we have to write a lot of parameter combinations to test and with `ids` then it becomes a hassle to keep `"param1, expected", [...]` and `ids=["...", ...]` in sync. So we can use this and label the specific test case with its `id`. E.g.
    ```py
    @mark.parametrize(
        "n, m, expected",
        [
            param(0.1, 0.2, approx(0.3)),
            param(1.0, 2.0, approx(3.0)),
            param(-4.0, -1.0, approx(-5.0)),
        ],
    )
    def test_sum_param(n, m, expected):
        assert n + m == expected


    @mark.parametrize(
        "n, m, expected",
        [
            param(0.1, 0.2, approx(0.3), id="point_one"),
            param(1.0, 2.0, approx(3.0), id="one"),
            param(-4.0, -1.0, approx(-5.0), id="negative_four"),
        ],
    )
    def test_sum_id_param(n, m, expected):
        assert n + m == expected
    ```
    The Output is 
    ```txt
    tests/test_param.py::test_sum_param[0.1-0.2-expected0] PASSED       [ 58%]
    tests/test_param.py::test_sum_param[1.0-2.0-expected1] PASSED       [ 66%]
    tests/test_param.py::test_sum_param[-4.0--1.0-expected2] PASSED     [ 75%]
    tests/test_param.py::test_sum_id_param[point_one] PASSED            [ 83%]
    tests/test_param.py::test_sum_id_param[one] PASSED                  [ 91%]
    tests/test_param.py::test_sum_id_param[negative_four] PASSED        [100%]
    ```
- **Stacked `@pytest.mark.parametrize` (Cartesian product):** Stacking two `@pytest.mark.parametrize` decorators on one test runs every combination (M × N tests). E.g.
    ```py
    @pytest.mark.parametrize("a", [1, 2])
    @pytest.mark.parametrize("b", [10, 20])
    def test_combo(a, b): ...  # runs 4 times: (1,10), (1,20), (2,10), (2,20)
    ```

- **Testing stateful classes:** If you have an object with various states (state machine) then you must implement testing for every state, the transition, the result, when the object becomes obsolete.

### `monkeypatch`, Patch Targets & Auto-Teardown

- **Patching:** ? Temporarily swapping a real function, attribute, or env var for a fake one during a single test, then automatically restoring the original when the test ends. E.g., e.g., replacing real `time.sleep` with a do-nothing function. For this we use `monkeypatch`, a built-in `pytest` fixture. 

- **Why patch?:** Real `time.sleep()`, wall clocks (`time.monotonic()`), and host `os.environ` make tests slow or machine-dependent. So we just add `monkeypatch` as a test parameter.

- **`monkeypatch.setattr(...)`:** If an object is in the modules local namespace (`from time import sleep`, then sleep is in local namespace), then simply doing `def test_x(monkeypatch): ...` will not solve the problem. So, we use `monkeypatch.setattr(obj, "attr_name", new_value)`, where `.setattr` replaces `obj.attr_name` with `new_value` for that test only, then restores it automatically afterward. E.g.,
    ```py
    def test_example(monkeypatch):
        monkeypatch.setattr(math, "sqrt", lambda x: 99)  # math.sqrt(4) -> 99 here only
    ```
    ```py
    def test_fake_clock(monkeypatch):
        times = iter([10.0, 12.5])
        monkeypatch.setattr(some_module.time, "monotonic", lambda: next(times))
    ```

- **Other use of `monkeypatch`:** We also use `monkeypatch` for `env` variables, `dict`s etc. They are: `monkeypatch.setenv("VAR", "val")`, `monkeypatch.delenv("VAR", raising=False)` deleting an unset var doesn't raise `KeyError`, `monkeypatch.setitem(cfg, "key", val)` for `dicts`. E.g.,
    ```py
    import os
    import pytest

    def test_env_examples(monkeypatch):
        # 1. Force an env var to be absent (even if the user's shell set it)
        monkeypatch.delenv("API_MODE", raising=False)
        assert os.environ.get("API_MODE") is None

        # 2. Set an env var for this test only (env values must be strings)
        monkeypatch.setenv("API_MODE", "sandbox")
        assert os.environ["API_MODE"] == "sandbox"
        # After this test ends, pytest automatically restores os.environ["API_MODE"]


    def test_dict_example(monkeypatch):
        config = {"retries": 3, "debug": False}

        # 3. Temporarily override a dict key (and auto-restore after the test)
        monkeypatch.setitem(config, "retries", 0)
        assert config["retries"] == 0
    ```

### Fake testing functions

- **`Mock`:** When testing code that depends on another function, clock, or API client, writing custom dummy functions or fake classes by hand for every test gets tedious very fast. So, we have `Mock` (`from unittest.mock import Mock`), using which we can create a fake copy for the required object, and we can call it like a function, read or assign any attribute on it, and later inspect how it was called. Setting `return_value=...` tells the mock what to return whenever it is called. 

- **`MagicMock`:** It is a subclass of `Mock`, `from unittest.mock import MagicMock`. It pre-implements Python's dunder ("magic") methods (`__len__, __getitem__, __iter__, __enter__/__exit__`). A plain `Mock` does not support those dunder protocols.

    ```py
    from unittest.mock import MagicMock, Mock

    # 1. Normal callable returning a fixed value
    get_rate = Mock(return_value=83.5)
    assert get_rate("USD") == 83.5

    # 2. Fake object with attributes
    resp = Mock()
    resp.status_code = 200
    resp.json.return_value = {"ok": True}
    assert resp.json() == {"ok": True}

    # 3. Trap: plain Mock() fails on dunder protocols like len(), MagicMock works
    # len(Mock())  -> TypeError: object of type 'Mock' has no len()
    bag = MagicMock()
    bag.__len__.return_value = 3
    assert len(bag) == 3
    ```

- **`side_effect`:** `return_value` returns the same value regardless of the call. But IRL dependencies often show different behavior based upon the scenario. So `side_effect` gives a `Mock` dynamic per-call behavior. `side_effect` has priority above `return_value`.
    ```py
    from unittest.mock import Mock

    fetch = Mock(side_effect=[TimeoutError("slow"), {"id": 1}])
    # 1st call raises TimeoutError("slow"); 2nd call returns {"id": 1}

    clock = [0.0]
    def advance_clock(seconds: float) -> None:
        clock[0] += seconds

    fake_sleep = Mock(side_effect=advance_clock)
    fake_sleep(1.5)
    fake_sleep(2.5)
    assert clock[0] == 4.0
    ```

- **`@pytest.mark.xfail`:** We use ti for known *bugs* which are to be fixed in the future. It tells `pytest` that this test should fail. The `strict` (`bool`) parameter to be `True` if you want a warning where it doesn't fail. E.g.,
    ```py
    @pytest.mark.xfail(reason="bug: parse_port accepts 0", strict=True)
    def test_zero_port_bug():
        with pytest.raises(ValueError):
            parse_port("0")
    ```


- **Call Assertions:** This is for "What happened in the processing, besides the return value?" (like did it retry 3 times or 1 time?). Every `Mock` records a log of every call made to it. These are:
    - *`mock.call_count`:* total number of times `mock` was called.
    - *`mock.assert_called_once_with(*args, **kwargs)`:* passes only if `mock` was called exactly once with those exact arguments.
    - *`mock.call_args_list`:* ordered list of `call(...)` objects (`from unittest.mock import call`) for checking multi-call argument sequences.
    - *The silent-typo trap:* Since a normal `Mock` auto creates any attribute you touch (call on it), a typo like `mock.assrt_call_once()` is valid and creates a brand-new child mock named `assrt_called_once`.
    - *`Mock(spec=<function>)` This restricts the `mock` to the attributes that actually exist in `<function>`, so typos raise an error.

### Copy

- **``:** 

- **``:** 

- **``:** 


## What I struggled with
- *2026-12-05:* Didn't provided `pytest.raises` for every line that can raise error

## Open questions / revisit later
