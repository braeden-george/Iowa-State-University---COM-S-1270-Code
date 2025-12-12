# Braeden George        9-18-25
# Lab#3 - This code takes the interest charges, the fees, the loan amount, and the number of days in the loan term to find the annaul percentage rate.

def annualPercentageRate(charges, fees, loan, days):
    # Definition - An annual percentage rate (APR) measures the yearly cost of borrowing or income from investing, including fees, without considering compounding interest.
    # Formula - Annual Percentage Rate = (((Interest Charges + Fees) / Loan Amount) / Number of Days in the Loan Term) * 100
    # Citation - URL: https://www.investopedia.com/terms/a/apr.asp
    # Citation - Author: Jason Fernando
    # Citation - Date Created: 8-13-25
    # Citation - Date Accessed: 9-18-25
    
    return (((charges + fees) / loan) / days) * 100

def main():
    charges = int(input("Enter the interest charges: "))
    fees = int(input("Enter the fees: "))
    loan = int(input("Enter the loan amount: "))
    days = int(input("Enter the number of days in the loan term: "))
    answer = annualPercentageRate(charges, fees, loan, days)
    print(f"The annual percentage rate is: {answer} %")

if __name__ == "__main__":
    main()