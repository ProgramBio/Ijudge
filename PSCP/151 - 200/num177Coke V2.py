"""Coke Script"""
def coke():
    """Coke"""
    a = int(input())
    b = int(input())
    c = int(input())
    d = int(input())
    max_price = a * d

    if not b or not d:
        print(max_price)
        return

    discount_count = (d - 1) // b
    discount = discount_count * (a - c)

    ans_price = max_price - discount
    print(ans_price)
coke()
