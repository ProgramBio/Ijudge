"""Top"""
def top():
    """Top Script"""
    n = int(input())
    highest = 0
    many = 0
    for _ in range(n):
        score = int(input())
        if score > highest:
            highest = score
            many = 1
        elif score == highest:
            many += 1
    print(highest)
    print(many)
top()
