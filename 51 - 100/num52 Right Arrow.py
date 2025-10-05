"""Right Arrow"""
import math
def rightarrow():
    """Right Arrow Script"""
    k = int(input())
    n = int(input())
    test = 0
    if n == 5:
        test = 1
    elif n >= 7:
        test = 1 + ((n - 5) // 2)
    for i in range(n):
        if i == math.ceil(n * 0.5) - 1:
            print((" " * i) + "*" * k)
        else:
            if i < math.ceil(n * 0.5) - 1:
                print((" " * i) + "*" * k)
            else:
                print((" " * (math.ceil(n * 0.5)-(i - test)) + "*" * k))
rightarrow()
