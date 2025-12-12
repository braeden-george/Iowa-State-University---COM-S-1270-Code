# Braeden George      10/30/2025
# Lab#7 - This code finds if the given words are a palindrome.

def palindromeList(palList):
    palindrome = True
    first = int(0)
    last = int(len(palList) - 1)
    for i in palList:
        if palList[first] == palList[last]:
            palindrome = True
        else:
            palindrome = False
            break
        first += 1
        last -= 1
    return palindrome

def main():
    a = True
    palList = []
    while a == True:
        word = str(input("Enter a word (press * to quit): "))
        for ch in word:
            if ch not in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz*":
                valid = False
                break
            else:
                valid = True
        if valid == True and word == "*":
            a = False
        elif valid == True:
            palList.append(word)
        else:
            print("Please only enter a valid word or * to quit")
    print(palindromeList(palList))

if __name__ == "__main__":
    main()