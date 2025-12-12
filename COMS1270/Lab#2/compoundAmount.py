# Braeden George        9-18-25
# Lab#2 - This code takes the principal amount, the interest rate, the amount of compounds in a year, and the number of years to find the compound amount.

# Definition - Compound interest is the interest you earn on interest.
# Formula - Compounds Interest = Principal * (1 + (Interest Rate/100) / Number of Compounds in a Year)^(Number of Compounds in a Year * Time)
# Citation - URL: https://www.investor.gov/additional-resources/information/youth/teachers-classroom-resources/what-compound-interest
# Citation - Date Accessed: 9-18-25

principal = int(input("Enter the principal amount: "))
rate = int(input("Enter the interest rate as a percentage (do not include the percent sign): "))
compounds = int(input("Enter the amound of times the interest compounds in a year: "))
time = int(input("Enter the time in years: "))

amount = principal * (1 + (rate/100) / compounds)**(compounds * time)

print(f"The compound amount is {amount}!")