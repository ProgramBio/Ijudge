"""Sequence IX"""
def sequence():
    """Sequence Script"""
    n = int(input())
    for i in range(1, n + 1):
        spaces = " " * (3 * (n - i))
        print(spaces, end="")
        for j in range(1, i + 1):
            print(f"{j:02}", end=" ")
        for j in range(i - 1, 0, -1):
            print(f"{j:02}", end=" ")
        print()
    for i in range(1, n ):
        spaces = " " * (3 * (n - i))
        print(spaces, end="")
        for j in range(1, i + 1):
            print(f"{j:02}", end=" ")
        for j in range(i - 1, 0, -1):
            print(f"{j:02}", end=" ")
        print()

sequence()
