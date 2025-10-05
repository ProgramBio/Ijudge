"""Calculator"""
def calculator():
    """Calculator Script"""
    num = int(input())
    n = 1
    count = 0
    while n <= num:
        count += len(str(n))
        n += 1
    count += num
    if num == 1:
        print(1)
    else:
        print(count)
calculator()
