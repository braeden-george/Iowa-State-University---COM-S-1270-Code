# Braeden George        9-26-2025
# Assignment #2
#
# This simple calculator can perform seven unique operations including addition, subtraction,
# and flood divison, or it can generate a random, lucky number!

import random

def calculator():
    oper = input("\nPlease choose an operator: [+], [-], [*], [/], [//], [%], [**]: ")
    if oper == "+" or oper == "-" or oper == "*" or oper == "/" or oper == "//" or oper == "%" or oper == "**":
        a = int(input("\nPlease choose the first interger: "))
        b = int(input("Please choose the second integer: "))
        if oper == "+":
            c = a + b
        elif oper == "-":
            c = a - b
        elif oper == "*":
            c = a * b
        elif oper == "**":
            c = a ** b
        elif oper == "/" or oper == "//" or oper == "%":
            if b == 0:
                print("\nERROR: Denominator = 0, changed denominator to 1")
                b = 1
                if oper == "/":
                    c = a / b
                elif oper == "//":
                    c = a // b
                elif oper == "%":
                    c = a % b
            elif oper == "/":
                c = a / b
            elif oper == "//":
                c = a // b
            elif oper == "%":
                c = a % b
        print(f"\nThe calculated result is: {c}\n")
    else:
        print("\nERROR: You have to enter '+', '-', '*', '/', '//', '%', or '**'. Please try again.\n")
        exit()
   
def luckyNumber():
    a = int(input("\nPlease enter the first integer: "))
    b = int(input("Please enter the second integer: "))
    if a<b:
        lucky = random.randrange(a, b+1)
    else:
        lucky = random.randrange(b, a+1)
    print(f"\nYour lucky number is: {lucky}\n")

def main():
    print("\nLucky Calculator!\n\nBy: Braeden George\n(COM S 1270 2)")
    print("\nWhat do you want to do?\n")
    resp = input("[c]alculator, [l]ucky number, [q]uit: ")
    if resp == "c":
        calculator()
    elif resp == "l":
        luckyNumber()
    elif resp == "q":
        print("\nSee ya!\n")
    else:
        print("\nERROR: That input is invalid. Please try again.\n")

if __name__ == "__main__":
    main()