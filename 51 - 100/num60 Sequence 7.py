"""Sequence VII"""
def sequence():
    """Sequence Script"""
    n = int(input())
    line = 0
    num = 1
    for _ in range(n):
        line += 1
        for _ in range(line):
            if num < line:
                print(num, end = " ")
                num += 1
            else:
                print(num)
                num = 1
    for _ in range(n - 1):
        line -= 1
        for _ in range(line):
            if num < line:
                print(num, end = " ")
                num += 1
            else:
                print(num)
                num = 1
sequence()
