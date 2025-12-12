def calculateTotal(std, prem, isMember):
    subTotal = 12.99 + (std * 4.00) + (prem * 7.00)
    if std % 3 == 0:
        subTotal = subTotal - (2 *(std/3))
    else:
        subTotal = subTotal - (2 *(std//3))
    if isMember == True:
        subTotal = subTotal - 5
    total = subTotal * 1.07
    return total

print(calculateTotal(4, 3, False))