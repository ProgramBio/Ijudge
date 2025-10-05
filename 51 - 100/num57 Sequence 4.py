"""Sequence IV"""
def sequence():
    """Sequence Script"""
    n = int(input())
    multi = n * n
    for i in range(1, multi + 1):
        if not i % n:
            print(i)
        else:
            print(i, end = " ")
sequence()
