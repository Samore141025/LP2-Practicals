# ---------- Backtracking Approach ----------

def is_safe(board, row, col, n):
    # Check column
    for i in range(row):
        if board[i] == col:
            return False

    # Check left diagonal
    i, j = row - 1, col - 1
    while i >= 0 and j >= 0:
        if board[i] == j:
            return False
        i -= 1
        j -= 1

    # Check right diagonal
    i, j = row - 1, col + 1
    while i >= 0 and j < n:
        if board[i] == j:
            return False
        i -= 1
        j += 1

    return True


def solve_nqueens_bt(row, board, n, solutions):
    if row == n:
        solutions.append(board.copy())
        return

    for col in range(n):
        if is_safe(board, row, col, n):
            board[row] = col
            solve_nqueens_bt(row + 1, board, n, solutions)
            board[row] = -1   # Backtrack


def nqueens_backtracking(n):
    board = [-1] * n
    solutions = []
    solve_nqueens_bt(0, board, n, solutions)
    return solutions


# ---------- Branch and Bound Approach ----------

def solve_nqueens_bb(row, n, cols, diag1, diag2, board, solutions):
    if row == n:
        solutions.append(board.copy())
        return

    for col in range(n):
        d1 = row - col + n - 1
        d2 = row + col

        if not cols[col] and not diag1[d1] and not diag2[d2]:
            board[row] = col
            cols[col] = diag1[d1] = diag2[d2] = True

            solve_nqueens_bb(row + 1, n, cols, diag1, diag2, board, solutions)

            # Backtrack
            board[row] = -1
            cols[col] = diag1[d1] = diag2[d2] = False


def nqueens_branch_and_bound(n):
    cols = [False] * n
    diag1 = [False] * (2 * n - 1)
    diag2 = [False] * (2 * n - 1)

    board = [-1] * n
    solutions = []

    solve_nqueens_bb(0, n, cols, diag1, diag2, board, solutions)
    return solutions


# ---------- Printing the Board ----------

def print_solutions(solutions, n):
    for idx, sol in enumerate(solutions, 1):
        print(f"\nSolution {idx}:")
        for r in range(n):
            for c in range(n):
                if sol[r] == c:
                    print("Q", end=" ")
                else:
                    print(".", end=" ")
            print()


# ---------- Main Program ----------
n = int(input("Enter value of N: "))

print("\n--- Using Backtracking ---")
bt_solutions = nqueens_backtracking(n)
print("Total solutions:", len(bt_solutions))
print_solutions(bt_solutions, n)

print("\n--- Using Branch and Bound ---")
bb_solutions = nqueens_branch_and_bound(n)
print("Total solutions:", len(bb_solutions))
print_solutions(bb_solutions, n)
