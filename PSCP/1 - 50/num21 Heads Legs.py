"""Heads Legs Script"""
def ani():
    """Heads Legs"""
    a = int(input())
    b = int(input())
    if (b - 2 * a) % 2:
        print("Impossible")
        return

    x = (b - 2 * a) // 2
    y = a - x

    if x < 0 or y < 0:
        print("Impossible")
    else:
        print(x, y)
ani()
