board = [
[' ', ' ', ' '],
[' ', ' ', ' '],
[' ', ' ', ' ']
]

def printBoard():
    for i in range(3):
        for j in range(3):
            print(board[i][j], end="")
            if(j < 2):
                print(" | ", end="")
        print()
        if(i < 2):
            print("--+---+--")
    
def checkWinner():
    for i in range(3):
        if(board[i][0] != ' ' and
           board[i][0] == board[i][1] and
           board[i][1] == board[i][2]):
            return board[i][0]

        if(board[0][i] != ' ' and 
           board[0][i] == board[1][i] and 
           board[1][i] == board[2][i]):
            return board[0][i]

    if(board[0][0] != ' ' and 
        board[0][0] == board[1][1] and 
        board[1][1] == board[2][2]):
            return board[0][0]

    if(board[0][2] != ' ' and 
        board[0][2] == board[1][1] and 
        board[1][1] == board[2][0]):
            return board[0][2]

    for i in range(3):
        for j in range(3):
            if(board[i][j] == ' '):
                return ' '
    return 'D'

def minimax(isXturn):
    result = checkWinner()
    if result == 'X':
        return 1
    if result == 'O':
        return -1
    if result == 'D':
        return 0
    if isXturn:
        best = -1000
        for i in range(3):
            for j in range(3):
                if(board[i][j] == ' '):
                    board[i][j] = 'X'
                    score = minimax(False)
                    board[i][j] = ' '
                    best = max(best, score)
        return best
    else:
        best = 1000
        for i in range(3):
            for j in range(3):
                if(board[i][j] == ' '):
                    board[i][j] = 'O'
                    score = minimax(True)
                    board[i][j] = ' '
                    best = min(best, score)
        return best

def computerMove():
    bestScore = -1000
    row, col = -1, -1
    for i in range(3):
        for j in range(3):
            if(board[i][j] == ' '):
                board[i][j] = 'X';
                score = minimax(False)
                board[i][j] = ' '
                if score > bestScore:
                    bestScore = score
                    row = i
                    col = j
    board[row][col] = 'X'
    print("Computer (X) Played:", row, col)

print("TIC TAC TOE")
print("You are 0, Computer is X..")
print("Enter Co ordinates from 0 to 2")

while True:
    row, col = map(int, input("Enter Co ordinates:").split())

    if(row < 0 or row > 2 or
       col < 0 or col > 2 or 
       board[row][col] != ' '):
        print("Invalid Move!!")
        continue
              
    board[row][col] = 'O'
    printBoard()
    
    result = checkWinner()
    if result == 'O':
        print("You Win!")
        break
    if result == 'D':
        print("Game is Draw!")
        break
    
    computerMove()
    printBoard()
    result = checkWinner()
    if result == 'X':
        print("You Lose!")
        break
    if result == 'D':
        print("Game is Draw!")
        break


    