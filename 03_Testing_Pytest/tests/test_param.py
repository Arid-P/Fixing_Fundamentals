from pytest import mark, approx, param


@mark.parametrize(
    "n, m, expected",
    [(0.1, 0.2, approx(0.3)), (1.0, 2.0, approx(3.0)), (-4.0, -1.0, approx(-5.0))],
)
def test_sum(n, m, expected):
    assert n + m == expected


@mark.parametrize(
    "n, m, expected",
    [(0.1, 0.2, approx(0.3)), (1.0, 2.0, approx(3.0)), (-4.0, -1.0, approx(-5.0))],
    ids=["point_one", "one", "negativ_four"],
)
def test_sum_id_basic(n, m, expected):
    assert n + m == expected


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
