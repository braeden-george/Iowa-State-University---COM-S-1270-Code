def evenSumCount(numbers):
    count = 0
    for i in range(len(numbers)):
        for j in range(i+1, len(numbers)):
            if (numbers[i] + numbers[j]) % 2 == 0:
                count += 1
            else:
                pass
    
    return count

print(evenSumCount([1]))