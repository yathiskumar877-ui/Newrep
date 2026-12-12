
board = [" " for _ in range(9)]

def display():
    print()
    for i in range(0, 9, 3):
        print(" | ".join(board[i:i+3]))
        if i < 6:
            print("--+---+--")
    print()

def check_winner():
    wins = [
        (0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)
    ]

    for a, b, c in wins:
        if board[a] == board[b] == board[c] != " ":
            return board[a]

    return None

def play():
    player = "X"

    print("WELCOME TO XO GAME!")
    print("Choose positions from 1 to 9")

    while True:
        display()

        try:
            pos = int(input(f"Player {player}, enter position: ")) - 1

            if pos < 0 or pos > 8 or board[pos] != " ":
                print("Invalid position! Try again.")
                continue

        except ValueError:
            print("Enter numbers only!")
            continue

        board[pos] = player

        winner = check_winner()

        if winner:
            display()
            print(f"Player {winner} WINS!")
            break

        if " " not in board:
            display()
            print("GAME DRAW!")
            break

        player = "O" if player == "X" else "X"

play()
