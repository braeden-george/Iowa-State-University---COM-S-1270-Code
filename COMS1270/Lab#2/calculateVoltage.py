# Braeden George        9-18-25
# Lab#2 - This code takes the current and the resistance and finds the voltage.

# Definition - Voltage is the total work required to move a unit of charge between two points in a static electric field.
# Formula - Voltage = Current * Resistance
# Citation - URL: https://byjus.com/physics/unit-of-voltage/
# Citation - Date Accessed: 9-18-25


I = int(input("Enter the current: "))
R = int(input("Enter the resistance: "))
V = I * R
print(f"The voltage with a current of {I} and a resistance of {R} is {V}!")