
def analyzeBook(title):
    with open(f'{title}.txt', 'r') as f:

        count = {}

        for line in f:
            for word in line.split():

                # remove punctuation
                word = word.replace('_', '').replace('"', '').replace(',', '').replace('.', '')
                word = word.replace('-', '').replace('?', '').replace('!', '').replace("'", "")
                word = word.replace('(', '').replace(')', '').replace(':', '').replace('[', '')
                word = word.replace(']', '').replace(';', '')

                # ignore case
                word = word.lower()

                # ignore numbers
                if word.isalpha():
                    if word in count:
                        count[word] = count[word] + 1
                    else:
                        count[word] = 1
    return count

def outputAnalysis(counts, title):
    keys = list(counts.keys())
    keys.sort()

    # save the word count analysis to a file
    with open(f'{title}_words.txt', 'w') as out:

        for word in keys:
            out.write(word + " " + str(counts[word]))
            out.write('\n')

def main():
    title = input("Please Enter Your Title:")
    countDict = analyzeBook(title)
    outputAnalysis(countDict, title)

if __name__ == "__main__":
    main()