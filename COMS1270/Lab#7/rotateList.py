# Braeden George      10/30/2025
# Lab#7 - This code takes a list and then rotates that list left and right based on the given rotate value.

def rotateList(intList, rot):
    if intList != 0:
        rotateList = intList[-rot:] + intList[:-rot]
    else:
        rotateList = intList
    return rotateList
        
def main():
    a = True
    intList = []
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
            intList.append(num)
        else:
            print("Please only enter an integer or * to quit")
    rot = int(input("Please enter a rotate value: "))
    print(rotateList(intList, rot))


if __name__ == "__main__":
    main()