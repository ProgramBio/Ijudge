"""Top Test Script"""
def top():
    """Top Test Script"""
    student = int(input())
    highest = 0
    num = 0
    while student > 0:
        score = int(input())
        if score == highest:
            num += 1
        if score > highest:
            highest = score
            num = 1
        student -= 1
    print(highest)
    print(num)
top()
