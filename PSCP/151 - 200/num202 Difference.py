"""Difference Script"""
def differnce():
    """Difference"""
    a = int(input())
    b = int(input())
    a_set = {None}
    b_set = {None}
    for _ in range(a):
        a_set.add(int(input()))
    for _ in range(b):
        b_set.add(int(input()))
    ans = sorted(a_set - b_set)
    for i in ans:
        print(i, end =" ")
differnce()
