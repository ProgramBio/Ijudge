"""Kangaloo Script"""
def shot():
    """Kangaloo"""
    x1 = int(input())
    x2 = int(input())
    x3 = int(input())
    setx = [x1, x2, x3]
    max_x = max(setx)
    min_x = min(setx)
    mid_x = sorted(setx)[1]
    if mid_x - min_x > max_x - mid_x:
        head = mid_x - min_x
    else:
        head = max_x - mid_x
    n = 0
    space = head
    while space > 0:
        n += 1
        space -= 1
    print(n-1)
shot()
