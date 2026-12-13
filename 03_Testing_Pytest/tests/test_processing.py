from pytest import raises, mark, param, approx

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
