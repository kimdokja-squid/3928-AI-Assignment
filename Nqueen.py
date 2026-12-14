def is_safe(board, row, col):
    for r in range(row):
        c = board[r]
        if c == col or abs(c - col) == abs(r - row):
            return False
    return True


def solve(board, row, n, solutions):
    if row == n:
        solutions.append(board[:])
        return
    for col in range(n):
        if is_safe(board, row, col):
            board[row] = col
            solve(board, row + 1, n, solutions)
            board[row] = -1


def print_board(board):
    n = len(board)
    for r in range(n):
        print(" ".join("Q" if board[r] == c else "." for c in range(n)))
    print()


def main():
    n = int(input("Enter the value of N: "))
    if n < 1:
        print("N must be at least 1.")
        return

    solutions = []
    solve([-1] * n, 0, n, solutions)

    if not solutions:
        print(f"No solution exists for N = {n}.")
        return

    print(f"\nTotal solutions for N = {n}: {len(solutions)}\n")
    print("First solution:")
    print_board(solutions[0])

    show_all = input("Print all solutions? (y/n): ").strip().lower()
    if show_all == "y":
        for i, sol in enumerate(solutions, 1):
            print(f"Solution {i}:")
            print_board(sol)


if __name__ == "__main__":
    main()