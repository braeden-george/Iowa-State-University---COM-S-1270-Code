# Braeden George        10-8-25
# Lab#5
# This code finds the total payement due, computed interst, principal due, and principal balance.

def totalPayment(principal, monthlyRate, payments):
    totalPayment = principal * ((monthlyRate * ((1 + monthlyRate) ** payments))/(((1 + monthlyRate) ** payments) - 1))
    return totalPayment

def computedInterest(principal, monthlyRate):
    computedInterest = principal * monthlyRate
    return computedInterest
    
def studentLoanAmorization(principal, monthlyRate, payments):
    total = totalPayment(principal, monthlyRate, payments)
    print("Period   Total Payment Due   Computed Interest   Principal Due   Principal Balance")
    i = 1
    while i <= payments:
        print(i, end = '        ')
        print(f"{total:.2f}", end = '               ')
        interest = computedInterest(principal, monthlyRate)
        print(f"{interest:.2f}", end = '                ')
        principalDue = total - interest
        print(f"{principalDue:.2f}", end = '           ')
        principalBalance = principal - principalDue
        print(f"{abs(principalBalance):.2f}")
        principal = principalBalance
        i += 1

def main():
    principal = float(input("What is the Principal: "))
    yearlyInterestRate = float(input("What is the Yearly Interest in Percent: "))/100
    numberOfYears = int(input("What is the Number of Years: "))
    studentLoanAmorization(principal, yearlyInterestRate/12, numberOfYears*12)

if __name__ == "__main__":
    main()