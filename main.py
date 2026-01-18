# 40. TIC-TAC-TOE
board = [" "] * 9
player = "X"

def show():
    for i in range(0, 9, 3):
        print(board[i:i+3])

def win(p):
    w = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    return any(board[a]==board[b]==board[c]==p for a,b,c in w)

for _ in range(9):
    show()
    pos = int(input())
    board[pos] = player

    if win(player):
        show()
        print(player, "yutdi")
        break

    player = "O" if player == "X" else "X"
else:
    show()
    print("Durrang")
