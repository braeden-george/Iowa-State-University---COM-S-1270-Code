import random

def generateComputerMove():
    return random.choice(["Rock", "Paper", "Scissors"])

def determineWinner(p_move, c_move):
    if (p_move == "Rock" and c_move == "Paper") or (p_move == "Paper" and c_move == "Rock"):
        return "Paper"
    elif (p_move == "Rock" and c_move == "Scissors") or (p_move == "Scissors" and c_move == "Rock"):
        return "Rock"
    elif (p_move == "Scissors" and c_move == "Paper") or (p_move == "Paper" and c_move == "Scissors"):
        return "Scissors"
    else:
        return "Tie"

def playRound(p_move):
    c_move = generateComputerMove()
    winner = determineWinner(p_move, c_move)
    if winner == p_move:
        return "Player Wins!", c_move
    elif winner == c_move:
        return "Computer Wins!", c_move
    else:
        return "Tie", c_move

def main():
    rounds = int(input("How many rounds do you wanna play (must be odd): "))

    correct = False
    while correct == True:
        if rounds <= 0:
            print("Enter a positive and non-zero number!")
            rounds = int("How many rounds do you wanna play (must be odd): ")
        elif round % 2 == 0:
            print("Please enter an odd number!")
            rounds = int("How many rounds do you wanna play (must be odd): ")
        else:
            correct = False
    
    p_wins = 0
    c_wins = 0
    while True:
        print()
        p_move = str(input("What is your move: "))
        correct2 = True
        while correct2 == True:
            if p_move == "Rock" or p_move == "Scissors" or p_move == "Paper":
                correct2 = False
            else:
                print("Please enter Rock, Paper, or Scissors")
                print()
                p_move = str(input("What is your move: "))
        result, c_move = playRound(p_move)
        print(f"Computer move is {c_move}")
        if result == "Player Wins!":
            p_wins += 1
        elif result == "Computer Wins!":
            c_wins += 1
        print(result)
        if p_wins == (rounds/2) + 1:
            print()
            print("Player wins the game!")
            print("Thank you for playing!")
            break
        elif c_wins == (rounds/2) + 1:
            print()
            print("Computer wins the game!")
            print("Thank you for playing!")
            break
        print("Next round...")
        print()


            



if __name__ == "__main__":
    main()