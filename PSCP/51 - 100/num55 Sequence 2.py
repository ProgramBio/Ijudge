"""Sequence II"""
def sequence():
    """Sequence Script"""
    n = int(input())
    multi = n * n
    count = 0
    counttwo = -n
    countthree = 0
    while multi > 0:
        multi -= 1
        if not multi % n:
            if countthree < n:
                print(count * n)
            else:
                print(counttwo + (count * n))
            counttwo += 1
            count = 0
        else:
            if countthree < n:
                print(count * n, end = " ")
            else:
                print(counttwo + (count * n), end = " ")
        count += 1
        countthree += 1
sequence()
