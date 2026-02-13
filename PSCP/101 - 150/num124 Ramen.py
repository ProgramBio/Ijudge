import bisect

"""Ramen Bowl"""
def ramen():
    """Ramen Script"""
    N = int(input())
    bowls = [int(input()) for _ in range(N)]
    tops = []
    for b in bowls:
        idx = bisect.bisect_right(tops, b)
        if idx == len(tops):
            tops.append(b)
        else:
            tops[idx] = b
    print(len(tops))
ramen()
