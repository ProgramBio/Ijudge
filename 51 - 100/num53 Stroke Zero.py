"""Triangel"""
def stroke():
    """Triangel Script"""
    n = int(input())
    for i in range(n):
        if not i or i == 1 or i == n - 1:
            print("0 " * (i) + "0")
        else:
            print("0","1 " * (i - 1) + "0")
stroke()
