"""Bill"""
def bill():
    """Bill"""
    money = int(input())
    ser = money*0.1
    if ser < 50:
        ser = 50
    elif ser > 1000:
        ser = 1000
    vat = (money + ser) + ((money + ser) * 0.07)
    print(f"{vat:.2f}")
bill()
