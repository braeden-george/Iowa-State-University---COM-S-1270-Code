# Braeden George        12-7-2025
# Assignment#6
# This code is similar to the game Candy Land. I call it Candy Realm!

import random
def moveCard():
    pass

def generateBoard(numCards):
    board = numCards*["R", "O", "Y", "G", "B", "P"]
    return board

def shuffleCards():
    cards = 3*["R", "O", "Y", "G", "B", "P"]
    random.shuffle(cards)
    return cards

class player:
    
    def __init__(self, character, board, cardOrder):
        self.character = character
    
    def __str__(self):
        return self.character
    
    def shuffleCards(self):
        self.cardOrder = shuffleCards()
    
    def movePlayer(self, board, cardOrder):
        color = cardOrder[0]
        self.colorIndex = self.updatedBoard[1:].index(color)
        self.updatedBoard = self.updatedBoard[self.colorindex+1:]

def playGame():
    while True:
        try:
            players = int(input("How many human players? Enter a number [1] - [4]: "))
            break
        except ValueError or players not in (1, 2, 3, 4):
            print("ERROR: That is not an accpetable input. Please enter a number [1] - [4].")
    
    while True:
        try:
            numCards = int(input("How many copies of each color would you like to have? Enter a number [2] - [5]: "))
            break
        except ValueError or numCards not in (2, 3, 4, 5):
            print("ERROR: That is not an accpetable input. Please enter a number [2] - [5].")
        
    cardOrder = shuffleCards()
    board = generateBoard(numCards)
    win = False

    player1 = str(player("1", board, cardOrder)).rjust(7)
    player2 = str(player("2", board, cardOrder)).rjust(7)
    player3 = str(player("3", board, cardOrder)).rjust(7)
    player4 = str(player("4", board, cardOrder)).rjust(7)

    print(player1)
    print(player2)
    print(player3)
    print(player4)
    print("START " + "  ".join(item for item in board) + " GOAL")

    turnNumber = 1
    while win == False:
        if turnNumber % 4 == 1:
            while True:
                try:
                    playerDecision = str(input("Player 1: Would you like to [d]raw a card, [s]huffle the deck, or [q]uit: "))
                    break
                except playerDecision not in ("d", "s", "q"):
                    print("ERROR: That is not an accpetable input. Please enter 'd' or 's' or 'q'")
            if playerDecision == "d":
                player1.movePlayer()
                print(f"Player 1 draws {cardOrder[0]}")
            elif playerDecision == "s":
                cardOrder = shuffleCards()
                print("The cards have been shuffled.")
            else:
                print("Thanks for playing!")
                break
            turnNumber += 1

            print("START " + "  ".join(item for item in board) + " GOAL")
        elif turnNumber % 4 == 2:
            if players == 2:
                while True:
                    try:
                        playerDecision = str(input("Player 2: Would you like to [d]raw a card, [s]huffle the deck, or [q]uit: "))
                        break
                    except playerDecision not in ("d", "s", "q"):
                        print("ERROR: That is not an accpetable input. Please enter 'd' or 's' or 'q'")
                if playerDecision == "d":
                    player2.movePlayer()
                    print(f"Player 2 draws {cardOrder[0]}")
                elif playerDecision == "s":
                    cardOrder = shuffleCards()
                    print("The cards have been shuffled.")
                else:
                    print("Thanks for playing!")
                    break 
            else:
                computerMove = random.choice[0, 1]
                if computerMove == 0:
                    player2.movePlayer
                    print(f"Player 2 draws {cardOrder[0]}")
                else:
                    cardOrder = shuffleCards()
                    print("The cards have been shuffled.")
            turnNumber += 1

        elif turnNumber % 4 == 3:
            if players == 3:
                while True:
                    try:
                        playerDecision = str(input("Player 3: Would you like to [d]raw a card, [s]huffle the deck, or [q]uit: "))
                        break
                    except playerDecision not in ("d", "s", "q"):
                        print("ERROR: That is not an accpetable input. Please enter 'd' or 's' or 'q'")
                if playerDecision == "d":
                    player3.movePlayer()
                    print(f"Player 3 draws {cardOrder[0]}")
                elif playerDecision == "s":
                    cardOrder = shuffleCards()
                    print("The cards have been shuffled.")
                else:
                    print("Thanks for playing!") 
                    break
            else:
                computerMove = random.choice[0, 1]
                if computerMove == 0:
                    player3.movePlayer
                    print(f"Player 3 draws {cardOrder[0]}")
                else:
                    cardOrder = shuffleCards()
                    print("The cards have been shuffled.")
            turnNumber += 1

        else:
            if players == 4:
                while True:
                    try:
                        playerDecision = str(input("Player 4: Would you like to [d]raw a card, [s]huffle the deck, or [q]uit: "))
                        break
                    except playerDecision not in ("d", "s", "q"):
                        print("ERROR: That is not an accpetable input. Please enter 'd' or 's' or 'q'")
                if playerDecision == "d":
                    player4.movePlayer()
                    print(f"Player 4 draws {cardOrder[0]}")
                elif playerDecision == "s":
                    cardOrder = shuffleCards()
                    print("The cards have been shuffled.")
                else:
                    print("Thanks for playing!") 
                    break
            else:
                computerMove = random.choice[0, 1]
                if computerMove == 0:
                    player4.movePlayer
                    print(f"Player 4 draws {cardOrder[0]}")
                else:
                    cardOrder = shuffleCards()
                    print("The cards have been shuffled.")  
            turnNumber += 1       

def mainMenu(userInput):
    if userInput == "p":
        playGame()
    elif userInput == "i":
        print("You will have the option to move the draw a card or shuffle the deck.")
        print("If you choice to shuffle, the order of the cards will be shuffle.")
        print("If you choose to draw a card, the you will move to the next space of that color.")
        print("First player to get to the last color wins the game!")
    elif userInput == "q":
        print("Thanks for playing!")
    else:
        print("ERROR: That is not an acceptable input. Please enter 'p', 'i', or 'q'.")

def main():
    print("Candy Realm!")
    print()
    print("By: Braeden George")
    print("[COM S 127 2]")
    print()
    print("-----------------------------------------------------------------")

    userInput = str(input("MAIN MENU: [p]lay game, [i]nstructions, [q]uit: "))
    while userInput not in ("p", "q", "i"):
        print("ERROR: That is not an acceptable input. Please enter 'p', 'i', or 'q'.")
        userInput = str(input("MAIN MENU: [p]lay game, [i]nstructions, [q]uit: "))
    mainMenu(userInput)

if __name__ == "__main__":
    main()
