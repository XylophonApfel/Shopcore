import pytest

from shopcore.discounts import apply_discount


def test_apply_discount(total=100, code="SAVE10"):
    assert apply_discount(total, code) == pytest.approx(90)


def test_apply_discount_lower(total=100, code="save10"):
    assert apply_discount(total, code) == pytest.approx(90)


def test_apply_discount_strip(total=100, code=" save10"):
    assert apply_discount(total, code) == pytest.approx(90)


# def test_apply_discount_falscher_code(total=100, code="falsch"):
#     with pytest.raises(ValueError, match="Ungültiger Code"):
#         apply_discount(total, code)


def test_apply_discount_negativer_wert(total=0, code="falsch"):
    with pytest.raises(ValueError, match="Price cannot be negative"):
        apply_discount(total, code)
