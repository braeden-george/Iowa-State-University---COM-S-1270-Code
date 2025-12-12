# Braeden George        9-18-25
# Lab#2 - This lab takes the voltage and the resistance to find the current.

# Definition - Electrical current is the rate at which electrons flow past a point in a complete electrical circuit.
# Formula - Current = Voltage / Resistance
# Citation - URL: https://www.fluke.com/en-us/learn/blog/electrical/what-is-current?srsltid=AfmBOoo0q4QrrVcOCZLuoyWi6n2VvPc8tEnyoybuVUQV6LWrXlyHeEQx
# Citation - Date Accessed: 9-18-25

V = int(input("Enter the voltage: "))
R = int(input("Enter the resistance: "))
I = V/R
print(f"The current with a voltage of {V} and a resistance of {R} is {I}!")