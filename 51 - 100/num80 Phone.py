"""Phone Number Script"""
def phonenum():
    """Phone Number Script"""
    num = str(input())
    dom = str(input())
    if num[0] != "0":
        return
    if len(num) == 9:
        if dom == "Domestic":
            print(num[0:1], num[1:5], num[5:10])
        else:
            print("+66", num[1:5], num[5:10])
    elif len(num) == 10:
        if dom == "Domestic":
            print(num[0:2], num[2:6], num[6:11])
        else:
            print("+66" + num[1], num[2:6], num[6:11])
phonenum()
