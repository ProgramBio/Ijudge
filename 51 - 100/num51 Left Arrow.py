"""Left Arrow"""
import math
def leftarrow():
    """Left Arrow Script"""
    k = int(input())
    n = int(input())
    for i in range(n):
        if i == math.ceil(n * 0.5) - 1:
            print("*"*k)
        else:
            if i < math.ceil(n * 0.5) - 1:
                print((" " * (math.ceil(n * 0.5) - (i + 1))) + "*" * k)
            else:
                print((" " * (i - math.ceil(n * 0.5) + 1) + "*" * k))
leftarrow()
