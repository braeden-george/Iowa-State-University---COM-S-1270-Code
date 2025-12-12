from rockPaperScissors import generateComputerMove, determineWinner, playRound

def test_generateComputerMove():
    assert generateComputerMove() == "Rock" or "Paper" or "Scissors"

def test_determineWinner():
    assert determineWinner("Rock", "Paper") == "Paper"
    assert determineWinner("Rock", "Scissors") == "Rock"
    assert determineWinner("Paper", "Scissors") == "Scissors"
    assert determineWinner("Paper", "Rock") == "Paper"
    assert determineWinner("Scissors", "Rock") == "Rock"
    assert determineWinner("Scissors", "Paper") == "Scissors"
    assert determineWinner("Rock", "Rock") == "Tie"
    assert determineWinner("Paper", "Paper") == "Tie"
    assert determineWinner("Scissors", "Scissors") == "Tie"

def test_playRound():
    _, c_move = playRound("Rock")
    if c_move == "Paper":
        assert playRound("Rock") == "Computer Wins!", _
        assert playRound("Scissors") == "Player Wins!", _
    elif c_move == "Rock":
        assert playRound("Scissors") == "Computer Wins!", _
        assert playRound("Paper") == "Player Wins!", _
    elif c_move == "Scissors":
        assert playRound("Rock") == "Player Wins!", _
        assert playRound("Paper") == "Computer Wins!", _
    else:
        assert playRound("Rock") == "Tie", _

