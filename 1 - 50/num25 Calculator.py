"""Calculator Script"""
def cal():
    """Calculator"""
    n = int(input())
    count = 0
    i = 1
    while i <= n:
        count += len(str(i))
        i += 1
    if n > 1:
        count += n - 1
        count += 1
    print(count)
cal()
