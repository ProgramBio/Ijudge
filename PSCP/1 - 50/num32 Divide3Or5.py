"""Divide3Or5 Script"""
def divide():
    """Divide3Or5"""
    n = int(input())
    start = 0
    ans = 0
    while start <= n:
        if not start % 3 or not start % 5:
            ans += start
        start += 1
    print(ans)
divide()
