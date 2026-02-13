import pytest
from number_utils import is_prime, factorial, gcd


#TESTS FOR is_prime 

def test_is_prime_basic():
    """Test basic prime and non-prime numbers"""
    assert is_prime(2) == True
    assert is_prime(3) == True
    assert is_prime(4) == False
    assert is_prime(5) == True
    assert is_prime(9) == False
    assert is_prime(17) == True
    assert is_prime(20) == False


@pytest.mark.parametrize("n, expected", [
    (0, False),   # 0 is not prime
    (1, False),   # 1 is not prime
    (2, True),    # Prime
    (3, True),    # Prime
    (97, True),   # Prime
    (100, False), # Not prime
    (997, True),  # Prime
])
def test_is_prime_param(n, expected):
    """Parametrized tests for various numbers"""
    assert is_prime(n) == expected


def test_is_prime_negative():
    """Negative numbers should raise ValueError"""
    with pytest.raises(ValueError, match="Negative numbers are not allowed"):
        is_prime(-5)


#TESTS FOR factorial

def test_factorial_basic():
    """Test factorial for small numbers"""
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(2) == 2
    assert factorial(3) == 6
    assert factorial(4) == 24
    assert factorial(5) == 120


@pytest.mark.parametrize("n, expected", [
    (0, 1),
    (1, 1),
    (5, 120),
    (7, 5040),
    (10, 3628800),
])
def test_factorial_param(n, expected):
    """Parametrized tests for various factorials"""
    assert factorial(n) == expected


def test_factorial_negative():
    """Negative numbers should raise ValueError"""
    with pytest.raises(ValueError, match="Factorial is not defined for negative numbers"):
        factorial(-3)


def test_factorial_float():
    """Float numbers should raise TypeError"""
    with pytest.raises(TypeError, match="Only integers are allowed"):
        factorial(5.5)


#TESTS FOR gcd

def test_gcd_basic():
    """Test GCD for various number pairs"""
    assert gcd(12, 8) == 4
    assert gcd(17, 19) == 1
    assert gcd(100, 75) == 25
    assert gcd(54, 24) == 6
    assert gcd(0, 5) == 5
    assert gcd(7, 0) == 7


@pytest.mark.parametrize("a, b, expected", [
    (48, 18, 6),
    (100, 10, 10),
    (13, 7, 1),
    (81, 27, 27),
    (-12, 8, 4),   # Negative numbers should work too
    (12, -8, 4),
    (-12, -8, 4),
    (0, 0, None),  # Special case, tested separately
])
def test_gcd_param(a, b, expected):
    """Parametrized tests for various number pairs"""
    if a == 0 and b == 0:
        with pytest.raises(ValueError):
            gcd(a, b)
    else:
        assert gcd(a, b) == expected


def test_gcd_zero_zero():
    """GCD of 0 and 0 should raise ValueError"""
    with pytest.raises(ValueError, match="GCD of 0 and 0 is not defined"):
        gcd(0, 0)


#FIXTURES

@pytest.fixture
def prime_numbers():
    """Fixture: Provides a list of prime numbers for testing"""
    return [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]


def test_is_prime_with_fixture(prime_numbers):
    """Test with fixture: All numbers in the list should be prime"""
    for number in prime_numbers:
        assert is_prime(number) == True
        


@pytest.fixture
def number_pairs():
    """Fixture: Provides number pairs and their expected GCDs"""
    return [
        (48, 18, 6),
        (100, 45, 5),
        (56, 98, 14),
        (17, 31, 1),
    ]


def test_gcd_with_fixture(number_pairs):
    """Test with fixture: Various number pairs with expected GCDs"""
    for a, b, expected in number_pairs:
        assert gcd(a, b) == expected

