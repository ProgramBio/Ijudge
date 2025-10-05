"""Tug-of-War"""
def tug():
    """Tug-of-War Script"""
    a = 0
    b = 0
    for _ in range(10):
        a += int(input())
    for _ in range(10):
        b += int(input())
    math = a - b
    if not math:
        print("AB")
    elif math > 0:
        print("B")
    else:
        print("A")
tug()
