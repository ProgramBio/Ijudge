"""Sequence III"""
def sequence():
    """Sequence Script"""
    n = int(input())
    multi = n * n
    m = 0
    test = 0
    count = 0
    while multi > 0:
        multi -= 1
        m += 1
        test += 1
        if m < n:
            print(test + count + 1, end = " ")
        else:
            count += 1
            m = 0
            print(test + count)
            test -= n
sequence()
