"""Pair Number"""
def pair():
    """Pair Number Script"""
    list_one = str(input()).strip("[]").split(", ")
    list_two = str(input()).strip("[]").split(", ")
    p = int(input())
    ans_count = 0
    list_one = list(map(int, list_one))
    list_two = list(map(int, list_two))
    list_one.sort()
    list_two.sort()
    for i in list_one:
        for x in list_two:
            if i + x == p:
                ans_count += 1
            elif i + x > p:
                break
    print(ans_count)
pair()
