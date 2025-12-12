# Braeden George        10-8-25
# Lab#5
# This code creates a diamond based on the number given.

def numberDiamond(num):
    for i in range(1, num+1):
        n = 0
        for k in range(0, num - i):
            print(end = ' ')
        for j in range(0, i):
            n += 1
            print(n, end = ' ')
        print()
    while i>0:
        i -= 1
        m = 0
        for q in range(0, num - i):
            print(end = ' ')
        for l in range(0, i):
            m += 1
            print(m, end = ' ')
        print()

def main():
    num = int(input("Enter a Number for the Pyramid: "))
    print()
    numberDiamond(num)

if __name__ == "__main__":
    main()