# Braeden George        11/20/2025
# Lab#9
# This lab test myMath.py for errors.
from myMath import add

def test_add():
    assert add(1, 1) == 2
    assert add(-1, 2) == 1
    assert add(-1, -3) == -4

from myMath import subtract

def test_subtract():
    assert subtract(2, 1) == 1
    assert subtract(-1, -1) == 0
    assert subtract(3, 0) == 3

from myMath import multiply

def test_multiply():
    assert multiply(1, 1) == 1
    assert multiply(2, 2) == 4
    assert multiply(-1, 2) == -2

from myMath import divide

def test_divide():
    assert divide(1, 1) == 1
    assert divide(2, 1) == 2
    assert divide(-3, 1) == -3

from myMath import power

def test_power():
    assert power(2, 3) == 8
    assert power(1, 1) == 1
    assert power(2, -2) == 0.25
    assert power(-2, 2) == 4
    assert power(6, 0) == 1

from myMath import factorial

def test_factorial():
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(5) == 120
    assert factorial(8) == 40320

from myMath import is_prime

def test_is_prime():
    assert is_prime(0) == False
    assert is_prime(-1) == False
    assert is_prime(5) == True
    assert is_prime(2) == True
    assert is_prime(17) == True
    assert is_prime(65) == False
    assert is_prime(4817) == True

from myMath import sum_of_digits

def test_sum_of_digits():
    assert sum_of_digits(123) == 6
    assert sum_of_digits(1) == 1
    assert sum_of_digits(5892) == 24
    assert sum_of_digits(300) == 3

from myMath import gcd

def test_gcd():
    assert gcd(24, 16) == 8
    assert gcd(25, 24) == 1
    assert gcd(950, 300) == 50
    assert gcd(0, 5) == 5
    assert gcd(5, 0) == 5

from myMath import fib

def test_fib():
    assert fib(0) == 0
    assert fib(1) == 1
    assert fib(2) == 1
    assert fib(9) == 34

from myMath import lcm

def test_lcm():
    assert lcm(6, 10) == 30
    assert lcm(4, 6) == 12
    assert lcm(12, 9) == 36
    assert lcm(12, 1) == 12
    assert lcm(-3, -2) == 6

from myMath import square_root

def test_square_root():
    assert square_root(4) == 2
    assert square_root(9) == 3
    assert square_root(64) == 8
    assert square_root(0) == 0

from myMath import abs_diff

def test_abs_diff():
    assert abs_diff(-3, 9) == 12
    assert abs_diff(8, 15) == 7
    assert abs_diff(-4, -64) == 60

from myMath import log

def test_log():
    assert log(100, 10) == 2
    assert log(8, 2) == 3
    assert log(7776, 6) == 5   

from myMath import mod

def test_mod():
    assert mod(20, 4) == 0
    assert mod(5, 3) == 2
    assert mod(955, 2) == 1
    assert mod(-543, 2) == 1

from myMath import mean

def test_mean():
    assert mean([8, 3, 2, 8, 3, 6]) == 5
    assert mean([3, 3, 3]) == 3
    assert mean([-3, -4, -9, -4]) == -5

from myMath import median

def test_median():
    assert median([1, 4, 7]) == 4
    assert median([1, 3, 4, 5]) == 3.5
    assert median([8, 9, 2, 3, 5]) == 5

from myMath import mode

def test_mode():
    assert mode([0, 0, 0, 2, 3, 1, 2, 1]) == 0
    assert mode([3, 3, 3]) == 3
    assert mode([8, 3, 8, 9, -10, 56]) == 8

from myMath import celsius_to_fahrenheit

def test_celsius_to_fahrenheit():
    assert celsius_to_fahrenheit(0) == 32
    assert celsius_to_fahrenheit(49) == 120.2
    assert celsius_to_fahrenheit(87) == 188.6
    assert celsius_to_fahrenheit(-5) == 23

from myMath import fahrenheit_to_celsius

def test_fahrenheit_to_celsius():
    assert fahrenheit_to_celsius(32) == 0
    assert fahrenheit_to_celsius(68) == 20
    assert fahrenheit_to_celsius(-40) == -40

from myMath import inverse

def test_inverse():
    assert inverse(1) == 1
    assert inverse(4) == 0.25
    assert inverse(-10) == -0.1

from myMath import triangular_number

def test_triangular_number():
    assert triangular_number(1) == 1
    assert triangular_number(0) == 0
    assert triangular_number(4) == 10
    assert triangular_number(8) == 36


