# Braeden George        10-16-25
# Lab#6
# This code finds the index where the substring of a string occurs using 3 different methods.
# If the substring never occurs, the code returns -1.

def findSubStringV1(string, substring):
    index = string.find(substring)
    return index

def findSubStringV2(string, substring):
    if substring in string:
        index = string.index(substring)
        return index
    else:
        return -1

def findSubStringV3(string, substring):
    n = 0
    m = len(substring)
    while m <= len(string):
        if string[n:m] == substring:
            return n
        elif m == len(string):
            return -1
        else:
            n += 1
            m += 1
     
def main():
    string = str(input("Enter the string: "))
    substring = str(input("Enter the substring: "))
    print(findSubStringV3(string, substring))

if __name__ == "__main__":
    main()