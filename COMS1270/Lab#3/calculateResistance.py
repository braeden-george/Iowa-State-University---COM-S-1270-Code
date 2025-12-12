# Braeden George        9-18-25
# Lab#3 - This code takes the voltage and the current to find the resistance.

def calculateResistance(V, I):
    # Definition - When an electric current flows through a bulb or any conductor, the conductor offers some obstruction to the current and this obstruction is known as electrical resistance.
    # Formula - Resistance = Voltage / Current
    # Citation - URL: https://byjus.com/physics/electrical-resistance/
    # Citation - Date Accessed: 9-18-25

    return V/I

def main():
    V = int(input("Enter the voltage: "))
    I = int(input("Enter the current: "))
    answer = calculateResistance(V,I)
    print(f"The resistance is: {answer}")

if __name__ == "__main__":
    main()