# Braeden George      10/30/2025
# Lab#7 - This code takes a serious of numbers and find the minimun and maximum values.

def findMin(numList):
    min = numList[0]
    for i in numList:
        if i < min:
            min = i
    return min

def findMax(numList):
    max = numList[0]
    for i in numList:
        if i > max:
            max = i
    return max

def main():
    a = True
    numList = []
    while a == True:
        num = str(input("Enter an integer (press * to quit): "))
        for ch in num:
            if ch not in "0123456789*":
                valid = False
                break
            else:
                valid = True
        if valid == True and num == "*":
            a = False
        elif valid == True:
            num = int(num)
            numList.append(num)
        else:
            print("Please only enter an integer or * to quit")
    print(f"The minimum value is {findMin(numList)}")
    print(f"The maximum value is {findMax(numList)}")

if __name__ == "__main__":
    main()