# Braeden George        9-18-25
# Lab#3 - This code takes user input for the length and width of a triangle and finds the perimeter of it.

def rectanglePerimeter(w, l):
    # Definition - The perimeter of a two-dimensional shape is the total length of the outline. To find the perimeter of a rectangle, we add the lengths of all four sides.
    # Formula - perimeter = 2 * width * length
    # Citation - URL: https://www.splashlearn.com/math-vocabulary/geometry/perimeter-of-a-rectangle
    # Citation - Date Accessed: 9-18-25

    return 2 * w * l

def main():
    l = int(input("Enter the length of the rectangle: "))
    w = int(input("Enter the width of the rectangle: "))
    answer = rectanglePerimeter(w, l)
    print(f"The perimeter of the rectangle is: {answer}")

if __name__ == "__main__":
    main()