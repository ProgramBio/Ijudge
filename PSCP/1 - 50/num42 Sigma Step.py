"""Sigma"""
def sigma():
    """Sigma Script"""
    x = int(input())
    y = int(input())
    n = int(input())
    ans = x
    if not n:
        print("error")
        return
    if (x < y and n < 0) or (x > y and n > 0):
        print("error")
        return

    ans = x
    while (x < y and n > 0) or (x > y and n < 0):
        x += n
        ans += x
    if x == y:
        print(ans)
    else:
        print(ans - x)
sigma()
