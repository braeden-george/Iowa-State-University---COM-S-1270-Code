# Braeden George        9-18-25
# Lab#3 - This code takes the distance and time from the user and outpts the distance traveled.

def distanceSpeedTime(s, t):
    # Definition - Distance is the total movement of an object without any regard to direction.
    # Formula - distance = speed * time
    # Citation - URL: https://byjus.com/physics/distance-and-displacement/
    # Citation - Date Accessed: 9-18-25
    
    return s * t

def main():
    s = int(input("Enter the speed in meters per second: "))
    t = int(input("Enter the time in seconds: "))
    answer = distanceSpeedTime(s, t)
    print(f"The distance is: {answer} m")

if __name__ == "__main__":
    main()