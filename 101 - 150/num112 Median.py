"""Median Script"""
def median():
    """Median Script"""
    al = str(input()).split(", ")
    al = list(map(float, al))
    al = sorted(al)
    listnum = len(al)
    if listnum % 2:
        print(f"{al[listnum // 2]:.2f}")
    else:
        pos1 = listnum / 2
        pos2 = pos1 + 1
        ans = (al[int(pos1 - 1)] + al[int(pos2 - 1)]) / 2
        print(f"{ans:.2f}")
median()
