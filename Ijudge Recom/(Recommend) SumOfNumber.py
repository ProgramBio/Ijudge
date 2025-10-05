"""Sum Of Number"""
def sumnum():
    """Sum Of Number Script"""
    need = int(input())
    plus = 0
    while True:
        num = int(input())
        if num == -1:
            break
        plus += num
        if plus == need:
            break
    print(plus)
sumnum()
