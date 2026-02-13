"""Sequence N"""
def sequence():
    """Sequence Script"""
    m = int(input())
    line = 0
    for _ in range(1,m + 1):
        line += 1
        for i in range(1, m + 1):
            if i in (1, m):
                print("*", end = "")
                if i == m:
                    print()
            elif line not in (1, m) and i == line:
                print("*", end = "")
            else:
                print(" ", end = "")
sequence()
