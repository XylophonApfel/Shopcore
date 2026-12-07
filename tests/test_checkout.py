import pytest

from shopcore.checkout import calculate_checkout_total
from shopcore.models import CartItem

# test


@pytest.fixture
def sample_cart():
    return [
        CartItem(price=10, quantity=2),
        CartItem(price=5, quantity=3),
    ]


def test_checkout_with_discount(sample_cart):
    assert calculate_checkout_total(sample_cart, "SAVE10") == pytest.approx(36.40)


def test_checkout_without_discount(sample_cart):
    assert calculate_checkout_total(sample_cart, "falsch") == pytest.approx(39.90)
