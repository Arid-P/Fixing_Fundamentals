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

- **``:** 

- **``:** 

- **``:** 

### `@pytest.mark.parametrize`, `ids`, `pytest.param`

- **``:** 

- **``:** 

- **``:** 

### Copy

- **``:** 

- **``:** 

- **``:** 


## What I struggled with
- *2026-12-05:* Didn't provided `pytest.raises` for every line that can raise error

## Open questions / revisit later
