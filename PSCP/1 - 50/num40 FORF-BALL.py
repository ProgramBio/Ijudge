"""FORF BALL"""
def ball():
    """Ball Script"""
    ans = 1
    sai = str(input()).upper()
    for i in sai:
        if i == "A":
            if ans == 1:
                ans = 2
            elif ans == 2:
                ans = 1
        elif i == "B":
            if ans == 2:
                ans = 3
            elif ans == 3:
                ans = 2
        elif i == "C":
            if ans == 1:
                ans = 3
            elif ans == 3:
                ans = 1
    print(ans)
ball()
