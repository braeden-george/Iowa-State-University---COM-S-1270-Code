# Braeden George        9-18-25
# Lab#2 - This lab takes the radius of a circle from the user and finds the circumference.

# Definition - The circumference is the length of the boundary of a circle.
# Formula - circumference = 2 * pi * radius
# Citation - URL: https://www.splashlearn.com/math-vocabulary/circumference-of-a-circle
# Citation - Date Accessed: 9-18-25

import math

r = int(input("What is the radius of the circle: "))
C = 2 * math.pi * r
print(f"The circumference of a circle with a radius of {r} is {C}!")