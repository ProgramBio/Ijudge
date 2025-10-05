"""Easy? Histogram Script"""
def easy():
    """Easy Histogram"""
    my_list = [i for i in str(input())]
    my_list.sort()
    my_list = sorted(my_list, key=lambda c: (c.lower(), c.isupper()))
    alnow = "a"
    streak = 0
    check = 0
    space = 0
    for i in my_list:
        if i == " ":
            space += 1
    for _ in range(space):
        my_list.pop(0)
    for i in my_list:
        if i == alnow:
            streak += 1
        else:
            print(alnow, "=", streak)
            streak = 1
        check += 1
        alnow = i
    print(alnow, "=", streak)
easy()
