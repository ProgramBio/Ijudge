"""Sum Of Num Script"""
def sumnum():
    """Sum Of Num"""
    need = int(input())
    n = 0
    plus = 0
    while True:
        n = int(input())
        if n != -1:
            plus += n
        if plus == need or n == -1:
            break
    print(plus)
sumnum()
