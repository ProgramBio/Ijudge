"""Pick Them Script"""
def pick():
    """Pick Them Script"""
    num = str(input()).split(" ")
    listt = []
    for i in num:
        if not int(i) % 3 or not int(i) % 5:
            listt.append(i)
    listt = listt[::-1]
    many = len(listt)
    if not many:
        print("Nope")
        return
    for i in range(many):
        print(listt[i])
pick()
