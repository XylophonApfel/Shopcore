import pytest

from shopcore.shipping import calculate_shipping_costs


@pytest.mark.parametrize("total, expected", [(60, 60), (49.99, 54.89)])
def test_shipping_cost(total, expected):
    assert calculate_shipping_costs(total) == expected


def test_shipping_cost_null(total=0):
    with pytest.raises(ValueError, match="Price cannot be negative"):
        calculate_shipping_costs(total)
