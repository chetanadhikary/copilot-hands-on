import math

def is_prime(n):
    """Determine whether a number is prime.

    Parameters:
        n (int): The integer to test for primality.

    Returns:
        bool: True if `n` is a prime number, False otherwise.

    Examples:
        >>> is_prime(2)
        True
        >>> is_prime(17)
        True
        >>> is_prime(18)
        False
        >>> is_prime(1)
        False

    Notes:
        - Numbers less than 2 are not prime.
        - The function handles even numbers efficiently by checking for 2 first.
        - For odd values, it tests divisibility only by odd factors up to the
          integer square root of `n`.
    """
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    for i in range(3, math.isqrt(n) + 1, 2):
        if n % i == 0:
            return False
    return True
