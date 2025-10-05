"""Sequence V"""
def sequence():
    """Sequence Script"""
    n = int(input())
    listt = []
    for i in range(1, n + 1):
        listt.append(i)
    listt.sort(reverse = True)
    for i in range(n):
        if not (i + 1) % 7:
            print(listt[i])
        else:
            print(listt[i], end = " ")
sequence()
