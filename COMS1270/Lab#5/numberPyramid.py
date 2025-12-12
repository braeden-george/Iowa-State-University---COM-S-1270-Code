# Braeden George        10-8-25
# Lab#5
# This code greates a number period based on the number given.

def numberPyramid(num):
    for i in range(1, num+1):
        n = 0
        for k in range(0, num - i):
            print(end = ' ')
        for j in range(0, i):
            n += 1
            print(n, end = ' ')
        print()

def main():
    num = int(input("Enter a Number for the Pyramid: "))
    numberPyramid(num)

if __name__ == "__main__":
    main()