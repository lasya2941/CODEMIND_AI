from main import calculate_sum

def test_calculate_sum():
    a = 10
    b = 20
    assert calculate_sum(a, b) == 30

def test_calculate_sum_negative():
    assert calculate_sum(-5, 5) == 0
    assert calculate_sum(-10, -20) == -30
