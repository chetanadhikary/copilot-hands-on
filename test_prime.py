# python
import pytest
from prime import is_prime

@pytest.mark.parametrize("n", [-10, -1, 0, 1])
def test_non_positive_numbers_are_not_prime(n):
    assert is_prime(n) is False

@pytest.mark.parametrize("n", [2, 3, 5, 7, 11, 13])
def test_small_primes(n):
    assert is_prime(n) is True

@pytest.mark.parametrize("n", [4, 6, 8, 9, 15, 21])
def test_small_composites(n):
    assert is_prime(n) is False

@pytest.mark.parametrize("n", [24, 100, 1000, 10000])
def test_even_numbers_greater_than_two_are_not_prime(n):
    assert is_prime(n) is False

@pytest.mark.parametrize("n", [4, 9, 49, 121, 169])  # 2^2,3^2,7^2,11^2,13^2
def test_perfect_squares_are_not_prime(n):
    assert is_prime(n) is False

def test_large_known_prime():
    # 104729 is the 10000th prime; used to verify function scales to larger inputs
    assert is_prime(104729) is True

def test_large_nearby_composite():
    # a nearby composite (even) number
    assert is_prime(104730) is False

def test_multiple_consecutive_numbers():
    # quick sequence check to ensure mixed results handled correctly
    values = {
        17: True,
        18: False,
        19: True,
        20: False,
        23: True,
        24: False
    }
    for n, expected in values.items():
        assert is_prime(n) is expected