"""View Office"""
def view():
    """View Script"""
    n = int(input())
    m = int(input())
    test_list = []
    ans_list = []
    for _ in range(n):
        test_list.append(str(input()).split(" "))
    where = str(input())
    count_list = len(test_list)
    if where == "Top":
        print()
    elif where == "Right":
        print()
    elif where == "Font":
        font_list = []
        for i in test_list:

    elif where == "Left":
        for i in range(count_list):
            ans_list.append(max(test_list[int(i)]))
    elif where == "Back":
        print()
    print(test_list)
    print(ans_list)
view()
