"""1oo Meters"""
def meters():
    """100 Meters Script"""
    save1 = float("inf")
    save2 = float("inf")
    save3 = float("inf")
    win1 = 0
    win2 = 0
    win3 = 0
    for i in range(8):
        num = float(input())
        if num < save3:
            if num < save2:
                if num < save1:
                    win3 = win2
                    win2 = win1
                    win1 = i + 1
                    save1 = num
                    continue
                win3 = win2
                win2 = i + 1
                save2 = num
                continue
            win3 = i + 1
            save3 = num
    print(win1, win2, win3)
meters()
