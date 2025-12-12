def maskDigits(text):
    result = ""
    for ch in text:
        if ch in "0123456789":
            result = result + "#"
        else:
            result = result + ch
    return result

print(maskDigits("Room 204"))