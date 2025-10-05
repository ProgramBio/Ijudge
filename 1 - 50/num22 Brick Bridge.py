"""Brick Bridge Script"""
def bridge():
    """Brick Bridge Script"""
    a = int(input())
    b = int(input())
    goal = int(input())
    n = goal // 5
    n = min(n, b)
    ans = goal - (n * 5)
    if ans <= a:
        print(ans)
    else:
        print(-1)
bridge()
