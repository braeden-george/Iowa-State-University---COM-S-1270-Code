# Braeden George      10/30/2025
# Lab#7 - This code finds the mean and median of a random list.

import random

def findMean(statList):
    # The mean is the average or the most common value in a collection of numbers.
    # https://corporatefinanceinstitute.com/resources/data-science/mean/
    sum = 0
    n = 0
    for i in statList:
        sum += i
        n += 1
    return sum/n

def findMedian(statList):
    # It’s the middle number in a sorted ascending or descending list of numbers.
    # https://www.investopedia.com/terms/m/median.asp
    n = 0
    for i in (statList):
        n += 1
    statList.sort()
    if n % 2 == 0:
        index1 = int(n/2 - 1)
        index2 = int(n/2)
        median = (statList[index2] + statList[index1])/2
    else:
        index = int((n-1)/2)
        median = statList[index]
    return median

def generateInput():
    list_length = random.randint(200, 500)
    statList = []
    for i in range(list_length):
        var = random.randint(1,2000)
        statList.append(var)
    return statList

def main():
    statList = generateInput()
    mean = findMean(statList)
    median = findMedian(statList)
    print("Mean: {0:.2f} Median {1:.2f}".format(mean, median))
    
if __name__ == "__main__":
    main()