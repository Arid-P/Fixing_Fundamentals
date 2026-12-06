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

### Copy

- **``:** 

- **``:** 

- **``:** 


## What I struggled with
- *2026-12-05:* Didn't provided `pytest.raises` for every line that can raise error

## Open questions / revisit later
