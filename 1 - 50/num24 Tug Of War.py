"""เกมหมึกกระดองชักเย่อ"""
def tug():
    """เกมหมึกกระดองชักเย่อ"""
    ateam = 0
    bteam = 0
    for _ in range(0,10):
        ateam += int(input())
    for _ in range(0,10):
        bteam += int(input())
    if ateam > bteam:
        print("B")
    elif ateam == bteam:
        print("AB")
    else:
        print("A")
tug()
