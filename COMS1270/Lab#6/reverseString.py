# Braeden George        10-15-25
# Lab#6
# This code takes a word input from the user and reverses the word using 5 different methods.

def reverseStringV1(word):
    reversed_word = word[-1::-1]
    return reversed_word

def reverseStringV2(word):
    reversed_word = "".join(reversed(word))
    return reversed_word

def reverseStringV3(word):
    reversed_word = ""
    for i in range(len(word) - 1, -1, -1):
        reversed_word += word[i]
    return reversed_word

def reverseStringV4(word):
    reversed_word = ""
    n = len(word)
    for i in word:
        n -= 1
        reversed_word += word[n]
    return reversed_word

def reverseStringV5(word):
    reversed_word = ""
    i = len(word) - 1
    while i >= 0:
        reversed_word += word[i]
        i -= 1
    return reversed_word

def main():
    word = str(input("Enter a word: "))
    print(reverseStringV5(word))

if __name__ == "__main__":
    main()