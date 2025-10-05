"""Coke Promotion Script"""
def coke():
    """Promotion"""
    a = int(input())
    b = int(input())
    c = int(input())
    d = int(input())
    n = 0
    money = a * d
    new = 0
    for _ in range(0 ,d - 1):
        n += 1
        while n == b:
            new += a - c
            n = 0
    if not b:
        sale = money
    else:
        sale = money - new
    print(sale)
coke()
