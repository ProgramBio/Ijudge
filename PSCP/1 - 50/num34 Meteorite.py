"""Meteorite Script"""
import math
def shot():
    """Meteorite"""
    a = float(input())
    b = int(input())
    c = float(input())
    n = 0
    ans = 0
    while a >= c:
        a /= b
        ans += math.pow(b, n)
        n += 1
    print(int(ans))
shot()
