# Braeden George        9-18-25
# Lab#3 - This lab takes the radius of a circle from the user and finds the circumference.
import math

def circleCircumference(r):
    # Definition - The circumference is the length of the boundary of a circle.
    # Formula - circumference = 2 * pi * radius
    # Citation - URL: https://www.splashlearn.com/math-vocabulary/circumference-of-a-circle
    # Citation - Date Accessed: 9-18-25
    
    return 2 * math.pi * r


def main():
    r = int(input("What is the radius of the circle: "))
    answer = circleCircumference(r)
    print(f"The circumference of the cirlce is: {answer}")

if __name__ == "__main__":
    main()