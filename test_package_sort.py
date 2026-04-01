"""Tests for package_sort.py."""

import math

import pytest
from hypothesis import given
from hypothesis import strategies as st

from package_sort import main, sort


# ---------------------------------------------------------------------------
# sort() – routing: STANDARD
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("width,height,length,mass", [
    pytest.param(10, 10, 10, 5,          id="typical-small-light-package"),
    pytest.param(99, 101, 100, 19,       id="volume-just-below-1M"),
    pytest.param(149, 1, 1, 19,          id="longest-dimension-just-below-150"),
    pytest.param(10, 10, 10, 19.999,     id="mass-just-below-20"),
])
def test_sort_standard_package_returns_standard(width, height, length, mass):
    assert sort(width, height, length, mass) == "STANDARD"


# ---------------------------------------------------------------------------
# sort() – routing: SPECIAL
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("width,height,length,mass", [
    pytest.param(10, 10, 10, 20,         id="heavy-only"),
    pytest.param(10, 10, 10, 1000,       id="very-heavy"),
    pytest.param(100, 100, 100, 5,       id="bulky-volume-at-threshold"),
    pytest.param(101, 100, 100, 5,       id="bulky-volume-above-threshold"),
    pytest.param(150, 10, 10, 5,         id="bulky-width-at-150"),
    pytest.param(10, 150, 10, 5,         id="bulky-height-at-150"),
    pytest.param(10, 10, 150, 5,         id="bulky-length-at-150"),
    pytest.param(200, 1, 1, 1,           id="bulky-width-above-150"),
    pytest.param(1, 200, 1, 1,           id="bulky-height-above-150"),
    pytest.param(1, 1, 200, 1,           id="bulky-length-above-150"),
])
def test_sort_special_package_returns_special(width, height, length, mass):
    assert sort(width, height, length, mass) == "SPECIAL"


# ---------------------------------------------------------------------------
# sort() – routing: REJECTED
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("width,height,length,mass", [
    pytest.param(100, 100, 100, 20,      id="bulky-by-volume-and-heavy"),
    pytest.param(150, 10, 10, 20,        id="bulky-by-dimension-and-heavy"),
    pytest.param(500, 500, 500, 100,     id="extremely-large-and-heavy"),
])
def test_sort_rejected_package_returns_rejected(width, height, length, mass):
    assert sort(width, height, length, mass) == "REJECTED"


# ---------------------------------------------------------------------------
# sort() – boundary values
# ---------------------------------------------------------------------------

def test_sort_volume_exactly_at_1M_returns_special():
    # 100 * 100 * 100 = 1 000 000 — at threshold, should be bulky
    assert sort(100, 100, 100, 1) == "SPECIAL"


def test_sort_volume_just_below_1M_returns_standard():
    # 100 * 100 * 99.99 ≈ 999 900 < 1 000 000
    assert sort(100, 100, 99.99, 1) == "STANDARD"


def test_sort_dimension_exactly_150_returns_special():
    assert sort(150, 1, 1, 1) == "SPECIAL"


def test_sort_dimension_just_below_150_returns_standard():
    # 149.99 < 150; volume = 149.99 << 1M
    assert sort(149.99, 1, 1, 1) == "STANDARD"


def test_sort_mass_exactly_20_returns_special():
    assert sort(1, 1, 1, 20) == "SPECIAL"


def test_sort_mass_just_below_20_returns_standard():
    assert sort(1, 1, 1, 19.99) == "STANDARD"


# ---------------------------------------------------------------------------
# sort() – input validation: TypeError
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("width,height,length,mass,bad_param", [
    pytest.param("10", 1, 1, 1,  "width",  id="width-string"),
    pytest.param(None, 1, 1, 1,  "width",  id="width-none"),
    pytest.param([10], 1, 1, 1,  "width",  id="width-list"),
    pytest.param(True, 1, 1, 1,  "width",  id="width-bool"),
    pytest.param(1, "10", 1, 1,  "height", id="height-string"),
    pytest.param(1, None, 1, 1,  "height", id="height-none"),
    pytest.param(1, True, 1, 1,  "height", id="height-bool"),
    pytest.param(1, 1, "10", 1,  "length", id="length-string"),
    pytest.param(1, 1, None, 1,  "length", id="length-none"),
    pytest.param(1, 1, True, 1,  "length", id="length-bool"),
    pytest.param(1, 1, 1, "10",  "mass",   id="mass-string"),
    pytest.param(1, 1, 1, None,  "mass",   id="mass-none"),
    pytest.param(1, 1, 1, False, "mass",   id="mass-bool"),
])
def test_sort_non_numeric_input_raises_type_error(width, height, length, mass, bad_param):
    with pytest.raises(TypeError, match=bad_param):
        sort(width, height, length, mass)


# ---------------------------------------------------------------------------
# sort() – input validation: ValueError
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("width,height,length,mass,bad_param", [
    pytest.param(0,         1, 1, 1,        "width",  id="width-zero"),
    pytest.param(-1,        1, 1, 1,        "width",  id="width-negative"),
    pytest.param(math.inf,  1, 1, 1,        "width",  id="width-inf"),
    pytest.param(math.nan,  1, 1, 1,        "width",  id="width-nan"),
    pytest.param(1,         0, 1, 1,        "height", id="height-zero"),
    pytest.param(1,        -1, 1, 1,        "height", id="height-negative"),
    pytest.param(1,  math.nan, 1, 1,        "height", id="height-nan"),
    pytest.param(1,         1, 0, 1,        "length", id="length-zero"),
    pytest.param(1,         1, -1, 1,       "length", id="length-negative"),
    pytest.param(1,         1, 1, 0,        "mass",   id="mass-zero"),
    pytest.param(1,         1, 1, -1,       "mass",   id="mass-negative"),
    pytest.param(1,         1, 1, -math.inf,"mass",   id="mass-neg-inf"),
])
def test_sort_invalid_value_raises_value_error(width, height, length, mass, bad_param):
    with pytest.raises(ValueError, match=bad_param):
        sort(width, height, length, mass)


# ---------------------------------------------------------------------------
# sort() – property-based tests (Hypothesis)
# ---------------------------------------------------------------------------

_positive_finite = st.floats(min_value=0.001, max_value=1e6, allow_nan=False, allow_infinity=False)


@given(
    width=_positive_finite,
    height=_positive_finite,
    length=_positive_finite,
    mass=_positive_finite,
)
def test_sort_any_valid_input_returns_known_stack(width, height, length, mass):
    assert sort(width, height, length, mass) in {"STANDARD", "SPECIAL", "REJECTED"}


@given(
    # All dims < 100 guarantees volume < 100^3 = 1 000 000 and all dims < 150
    width=st.floats(min_value=1.0, max_value=99.0, allow_nan=False, allow_infinity=False),
    height=st.floats(min_value=1.0, max_value=99.0, allow_nan=False, allow_infinity=False),
    length=st.floats(min_value=1.0, max_value=99.0, allow_nan=False, allow_infinity=False),
    mass=st.floats(min_value=1.0, max_value=19.0, allow_nan=False, allow_infinity=False),
)
def test_sort_package_below_all_thresholds_returns_standard(width, height, length, mass):
    assert sort(width, height, length, mass) == "STANDARD"


@given(
    width=st.floats(min_value=150.0, max_value=1e6, allow_nan=False, allow_infinity=False),
    height=_positive_finite,
    length=_positive_finite,
    mass=st.floats(min_value=20.0, max_value=1e6, allow_nan=False, allow_infinity=False),
)
def test_sort_bulky_and_heavy_package_always_returns_rejected(width, height, length, mass):
    # Width >= 150 guarantees bulky; mass >= 20 guarantees heavy → always REJECTED
    assert sort(width, height, length, mass) == "REJECTED"


# ---------------------------------------------------------------------------
# main() – CLI
# ---------------------------------------------------------------------------

def test_main_standard_package_prints_result_and_returns_0(capsys):
    result = main(["10", "10", "10", "5"])

    assert result == 0
    assert capsys.readouterr().out.strip() == "STANDARD"


def test_main_special_package_prints_result_and_returns_0(capsys):
    result = main(["100", "100", "100", "5"])

    assert result == 0
    assert capsys.readouterr().out.strip() == "SPECIAL"


def test_main_rejected_package_prints_result_and_returns_0(capsys):
    result = main(["100", "100", "100", "20"])

    assert result == 0
    assert capsys.readouterr().out.strip() == "REJECTED"


def test_main_wrong_arg_count_prints_usage_and_returns_1(capsys):
    result = main(["10", "10", "10"])

    assert result == 1
    assert "Usage" in capsys.readouterr().err


def test_main_no_args_prints_usage_and_returns_1(capsys):
    result = main([])

    assert result == 1
    assert "Usage" in capsys.readouterr().err


def test_main_non_numeric_arg_prints_error_and_returns_1(capsys):
    result = main(["abc", "10", "10", "10"])

    assert result == 1
    assert "Error" in capsys.readouterr().err


def test_main_negative_dimension_prints_error_and_returns_1(capsys):
    result = main(["10", "-5", "10", "10"])

    assert result == 1
    assert "Error" in capsys.readouterr().err


def test_main_type_error_prints_error_and_returns_1(capsys):
    result = main([None, "10", "10", "10"])

    assert result == 1
    assert "Error" in capsys.readouterr().err


def test_main_uses_sys_argv_when_called_with_no_args(monkeypatch, capsys):
    monkeypatch.setattr("sys.argv", ["package_sort.py", "10", "10", "10", "5"])

    result = main()

    assert result == 0
    assert capsys.readouterr().out.strip() == "STANDARD"
