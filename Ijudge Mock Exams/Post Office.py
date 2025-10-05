"""Post Office"""
def meters():
    """Post Office Script"""
    a = float(input())
    b = float(input())
    c = float(input())
    d = float(input())
    e = int(input())
    if e == 1:
        total1 = a
    else:
        discount = a * (b / 100)
        discounted_price = a - discount
        total1 = a + (e - 1) * discounted_price

    total2 = a * e
    if total2 >= d:
        total2 = total2 * (1 - c / 100)

    if total2 <= total1:
        print(2)
        print(f"{total2:.2f}")
    else:
        print(1)
        print(f"{total1:.2f}")
meters()
