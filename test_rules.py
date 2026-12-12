from rules import discount_percent


def test_discount_percent():
    assert discount_percent(0) == 0
    assert discount_percent(499) == 0 
    assert discount_percent(500) == 5
    assert discount_percent(999) == 5 
    assert discount_percent(1000) == 10
    assert discount_percent(1500) == 10