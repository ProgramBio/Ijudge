"""Backward Script"""
def back():
    """Backward Script"""
    sett = []
    while True:
        thisis = str(input())
        if thisis == "NULL":
            break
        sett.append(thisis)
    count = len(sett)
    while count > 0:
        count -= 1
        print(sett[count])
back()
