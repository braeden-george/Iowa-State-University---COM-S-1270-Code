# Braeden George      10/30/2025
# Lab#7 - This code takes a list of inputs and then the user inputs a variable to find. 
# The code then puts all intstances of that variable at the end of the list.

def endNum(intList, num):
    newList = intList
    sameList = []
    while num in newList:
        for i in range(len(newList)):
            if newList[i] == num:
                sameList.append(newList[i])
                newList = newList[:i] + newList[i+1:]
                break
    return newList + sameList

def main():
    a = True
    intList = []
    while a == True:
        number = str(input("Enter an integer (press * to quit): "))
        for ch in number:
            if ch not in "0123456789*":
                valid = False
                break
            else:
                valid = True
        if valid == True and number == "*":
            a = False
        elif valid == True:
            number = int(number)
            intList.append(number)
        else:
            print("Please only enter an integer or * to quit")
    num = int(input("Enter the number to find: "))
    print(endNum(intList, num))

if __name__ == "__main__":
    main()
        