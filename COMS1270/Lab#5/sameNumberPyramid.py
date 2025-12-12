# Braeden George        10-8-25
# Lab#5
# This code creates a pyramid based on the number given with all rows containing the same number.

def sameNumberPyramid(num):
    for i in range(1, num+1):
        for j in range(0, i):
            print(i, end = '  ')
        print()

def main():
    num = int(input("Enter a Number for the Pyramid: "))
    sameNumberPyramid(num)

if __name__ == "__main__":
    main()