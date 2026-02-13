"""Milk Script"""
def milk():
    """Milk Script"""
    a = float(input())
    b = int(input())
    c = int(input())
    d = float(input())
    if b:
        maximum = d // a
        promotion = (maximum // b) * c
        print(int(maximum + promotion))
    else:
        print(int(d // a))
milk()
