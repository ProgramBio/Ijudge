"""Stair"""
def stair():
    """Stair Script"""
    y = int(input())
    n = int(input())
    steps = [int(input()) for _ in range(n)]
    if any(h > y for h in steps):
        print("NO")
        return
    count_steps = 0
    current_height = 0
    for h in steps:
        if current_height + h > y:
            count_steps += 1
            current_height = 0
        current_height += h
    if current_height > 0:
        count_steps += 1
    print(count_steps)
stair()
