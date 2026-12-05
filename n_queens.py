def n_queens(n):
    solutions = 0
    used_cols = set()
    used_diag1 = set()
    used_diag2 = set()

    def place(row):
        nonlocal solutions
        if row == n:
            solutions += 1
            return
        for col in range(n):
            if col in used_cols:
                continue
            if (row + col) in used_diag1:
                continue
            if (row - col) in used_diag2:
                continue

            used_cols.add(col)
            used_diag1.add(row + col)
            used_diag2.add(row - col)

            place(row + 1)

            used_cols.remove(col)
            used_diag1.remove(row + col)
            used_diag2.remove(row - col)

    place(0)
    return solutions
