# Braeden George        10-8-25
# Lab#5
# This code creates a pyramid of stars based on the number given.

def starRightTriangle(num):
    for i in range(1, num+1):
        for j in range(0, i):
            print("*", end = ' ')
        print()

def main():
    num = int(input("Input the Height of the Pyramid: "))
    starRightTriangle(num)

if __name__ == "__main__":
    main()
