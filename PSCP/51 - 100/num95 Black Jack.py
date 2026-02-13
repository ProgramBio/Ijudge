"""Black Jack Script"""
def bj():
    """Black Jack Script"""
    inhand = int(input())
    listt = []
    n = 0
    sumtest = 0
    ihavea = 0
    for _ in range(inhand):
        listt.append(str(input()).capitalize())
    for i in listt:
        if i in ('J', 'Q', 'K'):
            sumtest += 10
        elif i == "A":
            ihavea += 1
        else:
            sumtest += int(i)
        n += 1
    for _ in range(ihavea):
        if sumtest > 10:
            sumtest += 1
        else:
            sumtest += 11
    if sumtest == 22 and ihavea == 2:
        sumtest = 12
    print(sumtest)
bj()
