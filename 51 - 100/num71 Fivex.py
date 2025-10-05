"""Five X Script"""
def fivex():
    """FIve X Script"""
    num = int(input())
    line = 1
    while line < num + 1:
        if not line % 5:
            re = "X"
        else:
            re = "*"
        print(re, end="")
        line += 1
fivex()
