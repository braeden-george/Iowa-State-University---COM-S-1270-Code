# Braeden George        9-18-25
# Lab#3 - The codes takes the time, initial velocity, and the acceleration to find the final velocity.

def velocityAccelerationTime(vi, a, t):
    # Definition - Final velocity refers to the instantaneous velocity of an object at a specific point in time or at the end of its motion. It represents how fast and in what direction an object is moving when it reaches its final position.
    # Formula - Final Velocity = Initial Velocity + (Acceleration * Time)
    # Citation - URL: https://fiveable.me/key-terms/ap-physics-1/final-velocity
    # Citation - Date Created: 2024
    # Citation - Date Accessed: 9-18-25

    return vi + (a*t)

def main():
    vi = int(input("Please enter the initial velocity in meters per second: "))
    a = int(input("Please enter the acceleration in meters per second squared: "))
    t = int(input("Please enter the time in second: "))
    answer = velocityAccelerationTime(vi, a, t)
    print(f"The final velocity is: {answer} m/s")

if __name__ == "__main__":
    main()
