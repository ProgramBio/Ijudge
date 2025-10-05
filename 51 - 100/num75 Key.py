"""Key Script"""
def key():
    """Key Script"""
    num = input()
    sumnum = 0
    change = 0
    for i in range(13):
        change = num[i]
        sumnum += int(change)
    threelast = int(num[10] + num[11] + num[12]) * 10
    ans = sumnum + threelast
    if ans / 10000 >= 1:
        ans = str(ans)
        newans = ans[5:0:-1]
        print(newans[::-1])
    elif ans < 1000:
        ans = int(ans)
        ans += 1000
        print(ans)
    else:
        print(ans)
key()
