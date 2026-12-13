from billing import apply_tax, to_cents


def test_to_cents_whole_dollars():
    assert to_cents(1) == 100
    assert to_cents(42) == 4200


def test_to_cents_with_cents():
    assert to_cents(1.23) == 123
    assert to_cents(0.07) == 7


def test_to_cents_rounds_to_nearest_cent():
    assert to_cents(0.019) == 2
    assert to_cents(0.014) == 1


def test_apply_tax_no_tax():
    assert apply_tax(100.0, 0.0) == 100.0


def test_apply_tax_adds_rate():
    assert apply_tax(100.0, 0.08) == 108.0
    assert apply_tax(9.99, 0.2) == 11.99
