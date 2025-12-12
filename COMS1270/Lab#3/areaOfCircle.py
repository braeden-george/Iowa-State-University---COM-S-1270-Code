# Braeden George        9-18-25
# Lab#3 - This code takes the radius of the circle from the user and finds the area.

import math

def areaOfCircle(r):
    # Definition - The area of a circle is the space occupied by the circle in a two-dimensional plane.
    # Formula - area = pi * radius^2
    # Citation - URL: https://www.cuemath.com/geometry/area-of-a-circle/
    # Citation - Date Accessed: 9-18-25
    
    return math.pi * (r ** 2)

def main():
    r = int(input("What is the radius of the circle: "))
    answer = areaOfCircle(r)
    print(f"The area of the circle is: {answer}")

if __name__ == "__main__":
    main()


