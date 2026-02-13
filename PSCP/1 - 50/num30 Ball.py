"""Ball Script"""
def ball():
    """Ball"""
    high = float(input())
    hightocm = high * 100
    bounce = 0
    while hightocm > 1:
        hightocm *= 3/5
        bounce += 1
    if high >= 1 or hightocm < 1:
        bounce -= 1
    print(bounce)
ball()
