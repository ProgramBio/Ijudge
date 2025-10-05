"""Sequence I"""
def sequence():
    """Sequence Script"""
    m = int(input())
    n = int(input())
    multi = m * n
    count = 0
    for i in range(1, multi + 1):
        count += 1
        if count != n:
            print(i, end = " ")
        else:
            count = 0
            print(i)
sequence()
