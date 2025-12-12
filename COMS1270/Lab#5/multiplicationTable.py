# Braeden George        10-8-25
# Lab#5
# This code creates a multiplication table based on a high and low number.

def multiplicationTable(lowNum, highNum):
    for j in range(lowNum, highNum + 1):
        n = 0
        for i in range (lowNum, highNum + 1):
            n = +1
            print(str(i*j).rjust(n+2), end=' ')
        print()

def main():
    lowNum = int(input("\nInput the Low Number: "))
    highNum = int(input("Input the High Number: "))
    print()
    multiplicationTable(lowNum, highNum)
    print()

if __name__ == "__main__":
    main()