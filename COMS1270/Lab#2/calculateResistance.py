# Braeden George        9-18-25
# Lab#2 - This code takes the voltage and the current to find the resistance.

# Definition - When an electric current flows through a bulb or any conductor, the conductor offers some obstruction to the current and this obstruction is known as electrical resistance.
# Formula - Resistance = Voltage / Current
# Citation - URL: https://byjus.com/physics/electrical-resistance/
# Citation - Date Accessed: 9-18-25

V = int(input("Enter the voltage: "))
I = int(input("Enter the current: "))
R = V/I
print(f"The resistance with a voltage of {V} and a current of {I} is {R}!")