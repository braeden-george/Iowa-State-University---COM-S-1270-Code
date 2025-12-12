# Braeden George        9-18-25
# Lab#3 - This code takes user input for the base and height of a rectangle and finds the area.

def areaOfRectangle(b, h):
    # Definition - The area of a rectangle is the region occupied within the boundary of the rectangle.
    # Formula - area = base * height
    # Citation - URL: https://www.cuemath.com/measurement/area-of-rectangle/
    # Citation - Date Accessed: 9-18-25

    return b * h

def main():
    b = int(input("Enter the base of the rectangle: "))
    h = int(input("Enter the height of the rectangle: "))
    answer = areaOfRectangle(b, h)
    print(f"The area of the rectangle is: {answer}")

if __name__ == "__main__":
    main()
