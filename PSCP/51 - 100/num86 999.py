"""999 หวยแดก Script"""
def ninenine():
    """หวยแดก Script"""
    n = int(input())
    l1 = input()
    l2 = input()
    wrong = 0
    for i in range(n):
        if int(l1[i]) + int(l2[i]) != 9:
            wrong += 1
    if not wrong:
        print("YES")
    else:
        print("NO", wrong)
ninenine()
