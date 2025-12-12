# Braeden George        10-16-25
# Lab#6
# This code checks whether or not the entered word is a palindrome using 2 different methods.

import reverseString

def palindromeCheckV1(word):
    reverse_word = reverseString.reverseStringV1(word)
    if word == reverse_word:
        return "That word is a palindrome!"
    else:
        return "That word is not a palindrome."

def palindromeCheckV2(word):
    first = 0
    last = -1
    palindromeCheck = True
    for i in range(len(word)):
        if word[first] == word[last]:
            first += 1
            last -= 1
        else:
            palindromeCheck = False
            break
    if palindromeCheck == True:
        return "That word is a palindrome!"
    else:
        return "That word is not a palindrome."      

def main():
    word = str(input("Enter a word: "))
    print(palindromeCheckV2(word))

if __name__ == "__main__":
    main()