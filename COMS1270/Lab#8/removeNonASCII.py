# Braeden George        11/5/2025
# Lab#8
# This code takes the name of a .txt file and takes out all of the non-ASCII characters.

def read_file(filename):
    file = open(filename, 'r')
    contents = file.read()
    file.close()
    return contents

def removeNonASCII(text):
    clean = ""
    for char in text:
        if ord(char) < 128:
            clean += char
    return clean

def cleanFileName(org_file, cleaned_text):
    cleanedFile = f"{org_file}_clean.txt"
    new_file = open(cleanedFile, 'w')
    new_file.write(cleaned_text)
    new_file.close()


def main():
    filename = input("Enter the name of your .txt file: ")
    txtFileName = filename + ".txt"
    contents = read_file(txtFileName)
    cleaned_text = removeNonASCII(contents)
    cleanFileName(filename, cleaned_text)

if __name__ == "__main__":
    main()