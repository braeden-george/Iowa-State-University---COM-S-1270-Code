def isPalindromeIterative(word):
    word = word.lower()
    first = 0
    last = -1
    for i in range(len(word)):
        if word[first] == word[last]:
            first += 1
            last -= 1
        else:
            return False
    return True

def isPalindromeRecursive(word):
    word = word.lower()
    if word[0] != word[-1]:
        return False
    if len(word) <= 2:
        return True
    newWord = word[1:-1]
    return isPalindromeRecursive(newWord)

def main():
    print(isPalindromeIterative("cat"))
    print(isPalindromeRecursive("racecar"))

if __name__ == "__main__":
    main()