# Braeden George        9-18-25
# Lab#2 - This code takes the radius of the circle from the user and finds the area.

# Definition - The area of a circle is the space occupied by the circle in a two-dimensional plane.
# Formula - area = pi * radius^2
# Citation - URL: https://www.cuemath.com/geometry/area-of-a-circle/
# Citation - Date Accessed: 9-18-25

import math

r = int(input("What is the radius of the circle: "))
area = math.pi * (r ** 2)
print(f"The area of the circle with a radius of {r} is {area}!")