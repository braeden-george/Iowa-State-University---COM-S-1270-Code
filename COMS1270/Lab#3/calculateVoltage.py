# Braeden George        9-18-25
# Lab#3 - This code takes the current and the resistance and finds the voltage.

def calculateVoltage(I, R):
    # Definition - Voltage is the total work required to move a unit of charge between two points in a static electric field.
    # Formula - Voltage = Current * Resistance
    # Citation - URL: https://byjus.com/physics/unit-of-voltage/
    # Citation - Date Accessed: 9-18-25
    
    return I * R

def main():
    I = int(input("Enter the current: "))
    R = int(input("Enter the resistance: "))
    answer = calculateVoltage(I, R)
    print(f"The voltage is: {answer}")

if __name__ == "__main__":
    main()