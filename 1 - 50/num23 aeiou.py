"""A E I O U Script"""
def script():
    """A E I O U"""
    n = int(input())
    time = 0
    count = 0
    sett = {"A","E","I","O","U"}
    for _ in range(time,n):
        time += 1
        alpha = str(input())
        if alpha in sett :
            count += 1
    print(count)
script()
