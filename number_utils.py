def is_prime(n):
    """
    Checks if a number is a prime number.

    Args:
        n: Positive integer
    Returns:
        True if n is prime, False otherwise  
    Raises:
        ValueError: If n is negative
    """
    if n < 0:
        raise ValueError("Negative numbers are not allowed")
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    
    # Check only odd divisors up to square root
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


def factorial(n):
    """
    Calculates the factorial of a number (n!).

    Args:
        n: Non-negative integer   
    Returns:
        n! (product of all numbers from 1 to n)   
    Raises:
        ValueError: If n is negative
        TypeError: If n is not an integer
    """
    if not isinstance(n, int):
        raise TypeError("Only integers are allowed")
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0:
        return 1
    
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def gcd(a, b):
    """
    Calculates the greatest common divisor (GCD) of two numbers.
    Uses the Euclidean algorithm.
    
    Args:
        a, b: Integers  
    Returns:
        Greatest common divisor of a and b   
    Raises:
        ValueError: If both numbers are 0
    """
    if a == 0 and b == 0:
        raise ValueError("GCD of 0 and 0 is not defined")
    
    a, b = abs(a), abs(b)  # Work with absolute values
    
    while b != 0:
        a, b = b, a % b
    return a