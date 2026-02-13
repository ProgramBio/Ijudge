"""Giraffe Script"""
def giraffe():
    """Giraffe Script"""
    giraffe_list = []
    check_point = 0
    ans = 0
    for _ in range(int(input())):
        giraffe_list.append(int(input()))
    for i in giraffe_list:
        if i > check_point:
            ans += 1
        check_point = i
    print(ans - 1)
giraffe()
