# Braeden George        9-18-25
# Lab#2 - This code takes user input for the length and width of a triangle and finds the perimeter of it.

# Definition - The perimeter of a two-dimensional shape is the total length of the outline. To find the perimeter of a rectangle, we add the lengths of all four sides.
# Formula - perimeter = 2 * width * length
# Citation - URL: https://www.splashlearn.com/math-vocabulary/geometry/perimeter-of-a-rectangle
# Citation - Date Accessed: 9-18-25

l = int(input("Enter the length of the rectangle: "))
w = int(input("Enter the width of the rectangle: "))
perimeter = 2 * w * l
print(f"The perimeter of a rectangle with a length of {l} and a width of {w} is {perimeter}!")