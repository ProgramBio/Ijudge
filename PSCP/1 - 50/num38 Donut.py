"""Donut Scirpt"""
def donut():
    """Donut Scirpt"""
    a = int(input())
    b = int(input())
    c = int(input())
    d = int(input())
    n = 0
    price = 0
    count = 0
    while count < d:
        count += 1
        n += 1
        price += a
        if n == b:
            n = 0
            count += c
    print(price, count)
donut()
