# Braeden George        9-18-25
# Lab#2 - This code takes the distance and time from the user and outpts the distance traveled.

# Definition - Distance is the total movement of an object without any regard to direction.
# Formula - distance = speed * time
# Citation - URL: https://byjus.com/physics/distance-and-displacement/
# Citation - Date Accessed: 9-18-25

s = int(input("Enter the speed in meters per second: "))
t = int(input("Enter the time in seconds: "))
distance = s * t
print(f"The distance with a speed of {s} meters per second after {t} seconds is {distance} meters!")