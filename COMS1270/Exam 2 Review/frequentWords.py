def frequentWords(s):
    punctuation_marks = [".", ",", "!", "?"]

    s = s.lower()

    cleaned = ""
    for char in s:
        if char not in punctuation_marks:
            cleaned += char
    
    words = cleaned.split()

    dict = {}
    for word in words:
        if word in dict:
            dict[word] += 1
        else:
            dict[word] = 1
    
    return dict

print(frequentWords("Wow! Wow! What a day, what a great day."))