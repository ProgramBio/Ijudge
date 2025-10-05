"""Orange Script"""
def orange():
    """Orange Script"""
    need = int(input())
    sold = int(input())
    cal = need
    sumnum = 0
    while cal > 0:
        n = cal * cal
        sumnum += n
        cal -= 1
    oraleft = sumnum - sold
    sumfloor = 0
    realfloor = 0
    while need > 0:
        floor = need * need
        sumfloor += floor
        need -= 1
        realfloor += 1
        if sumfloor > oraleft:
            break
    if oraleft > 1 and sold != 1:
        print(realfloor)
    elif not need and not sold:
        print(int(0))
    elif need == 1 and sold > need:
        print(int(0))
    elif sold == 1:
        print(realfloor-1)
    else:
        print(realfloor-1)
orange()
