"""Coke"""
def coke():
    """Coke"""
    a = int(input())
    b = int(input())
    c = int(input())
    d = int(input())
    if not b:
        print(a * d)
    else:
        if not d % b:
            discount = ((a - c) * (d // b)) - a
        else:
            discount = (a - c) * (d // b)
        price = (a * d) - discount
        print(price)
coke()
