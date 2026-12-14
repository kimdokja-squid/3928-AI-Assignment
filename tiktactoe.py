WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
]


def print_board(b):
    print()
    for r in range(3):
        print(" " + " | ".join(b[r * 3:r * 3 + 3]))
        if r < 2:
            print("---+---+---")
    print()


def winner(b):
    for x, y, z in WIN_LINES:
        if b[x] == b[y] == b[z] and b[x] != " ":
            return b[x]
    return None


def is_full(b):
    return " " not in b


def minimax(b, is_max, alpha, beta):
    w = winner(b)
    if w == "O":
        return 1
    if w == "X":
        return -1
    if is_full(b):
        return 0

    if is_max:
        best = -2
        for i in range(9):
            if b[i] == " ":
                b[i] = "O"
                best = max(best, minimax(b, False, alpha, beta))
                b[i] = " "
                alpha = max(alpha, best)
                if beta <= alpha:
                    break
        return best
    else:
        best = 2
        for i in range(9):
            if b[i] == " ":
                b[i] = "X"
                best = min(best, minimax(b, True, alpha, beta))
                b[i] = " "
                beta = min(beta, best)
                if beta <= alpha:
                    break
        return best


def best_move(b):
    best_score, move = -2, None
    for i in range(9):
        if b[i] == " ":
            b[i] = "O"
            score = minimax(b, False, -2, 2)
            b[i] = " "
            if score > best_score:
                best_score, move = score, i
    return move


def human_move(b):
    while True:
        try:
            pos = int(input("Your move (1-9): ")) - 1
            if 0 <= pos <= 8 and b[pos] == " ":
                b[pos] = "X"
                return
            print("That cell is invalid or already taken.")
        except ValueError:
            print("Please enter a number from 1 to 9.")


def main():
    board = [" "] * 9
    print("Tic-Tac-Toe: You are X, Computer is O")
    print("Cells are numbered 1-9, left to right, top to bottom.")
    first = input("Do you want to go first? (y/n): ").strip().lower() != "n"
    turn_human = first
    print_board(board)

    while True:
        if turn_human:
            human_move(board)
        else:
            board[best_move(board)] = "O"
            print("Computer moves:")
        print_board(board)

        w = winner(board)
        if w:
            print("You win!" if w == "X" else "Computer wins!")
            break
        if is_full(board):
            print("It's a draw!")
            break
        turn_human = not turn_human


if __name__ == "__main__":
    main()