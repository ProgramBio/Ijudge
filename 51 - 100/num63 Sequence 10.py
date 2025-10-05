"""Sequence XI"""
def sequence():
    """Sequence Script"""
    n = int(input())
    size = 2 * n - 1
    for row in range(size):
        for col in range(size):
            dist = min(row, col, size - 1 - row, size - 1 - col)
            num = f"{dist + 1:02}"
            if row == size - 1 and col == size - 1:
                print(num, end="")
            else:
                print(num, end=" ")
        print()
sequence()
