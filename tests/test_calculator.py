import math

import pytest

from calculator import (
    calculate_compound_interest,
    calculate_simple_interest,
    calculate_tax,
)


def test_calculate_simple_interest_with_standard_values() -> None:
    assert calculate_simple_interest(1000, 10, 2) == 200.0
    assert calculate_simple_interest(1500, 4.5, 3) == 202.5


def test_calculate_simple_interest_with_zero_values() -> None:
    assert calculate_simple_interest(0, 10, 2) == 0.0
    assert calculate_simple_interest(1000, 0, 0) == 0.0


@pytest.mark.parametrize("principal, rate, time", [(-1, 10, 2), (1000, -5, 2), (1000, 5, -2)])
def test_calculate_simple_interest_raises_for_negative_values(
    principal: float, rate: float, time: float
) -> None:
    with pytest.raises(ValueError):
        calculate_simple_interest(principal, rate, time)


def test_calculate_compound_interest_with_standard_values() -> None:
    assert math.isclose(calculate_compound_interest(1000, 10, 2), 1210.0)
    assert math.isclose(
        calculate_compound_interest(2000, 5, 3, n=4),
        2321.5090354459962,
    )


def test_calculate_compound_interest_with_zero_values() -> None:
    assert calculate_compound_interest(0, 10, 5) == 0.0
    assert calculate_compound_interest(1000, 0, 3, n=12) == 1000.0


@pytest.mark.parametrize(
    "principal, rate, time, n",
    [
        (-1, 10, 2, 1),
        (1000, -5, 2, 1),
        (1000, 5, -2, 1),
        (1000, 5, 2, 0),
        (1000, 5, 2, -1),
        (1000, 5, 2, 1.5),
    ],
)
def test_calculate_compound_interest_raises_for_invalid_values(
    principal: float, rate: float, time: float, n: int
) -> None:
    with pytest.raises(ValueError):
        calculate_compound_interest(principal, rate, time, n=n)


def test_calculate_tax_with_standard_values() -> None:
    assert calculate_tax(1000, 13) == 130.0
    assert calculate_tax(2500, 20) == 500.0


def test_calculate_tax_with_zero_values() -> None:
    assert calculate_tax(0, 13) == 0.0
    assert calculate_tax(1000, 0) == 0.0


@pytest.mark.parametrize("amount, tax_rate", [(-1000, 13), (1000, -1), (1000, 101)])
def test_calculate_tax_raises_for_invalid_values(amount: float, tax_rate: float) -> None:
    with pytest.raises(ValueError):
        calculate_tax(amount, tax_rate)
