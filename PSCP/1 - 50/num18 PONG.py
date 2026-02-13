"""PONG Script"""
def pong():
    """Pong Ya Script"""
    num = int(input())
    numstr = str(num)
    test = len(numstr)
    if not num % 3 or numstr[test-1:test-2:-1] == "3":
        ans = "PONG"
    else:
        ans = num
    print(ans)
pong()
