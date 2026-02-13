"""3n+1"""
def threenplusone():
    """3n+1 Script"""
    n = []
    ans = []
    count = 0
    allinlist = 0
    while True:
        num = int(input())
        allinlist += 1
        if not num:
            break
        n.append(num)
        ans.append(1)
    while count < allinlist-1:
        while n[count] != 1:
            if not  n[count] % 2:
                n[count] /= 2
                ans[count] += 1
            else:
                n[count] *= 3
                n[count] += 1
                ans[count] += 1
        print(ans[count])
        count += 1
threenplusone()
