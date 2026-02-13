"""Stardew Script"""
def stardew():
    """Stardew Script"""
    price = input()
    x, y , z = price.split(" ")
    x = int(x) * 10
    y = int(y) * 25
    z = int(z) * 3
    print(x + y + z)
stardew()
