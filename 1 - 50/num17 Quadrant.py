"""Quadrant Script"""
def quadrant():
    """Quadrant Script"""
    x = int(input())
    y = int(input())
    if not x and not y:
        print("O")
    elif not x and y:
        print("Y")
    elif x and not y:
        print("X")
    elif x > 0 < y:
        print("Q1")
    elif x < 0 < y:
        print("Q2")
    elif x < 0 > y:
        print("Q3")
    elif x > 0 > y:
        print("Q4")
quadrant()
