"""Paper"""
def paper():
    """Paper Script"""
    st = str(input())
    nd = str(input())
    ans = 2 ** (int(nd[1:]) -int(st[1:]))
    print(ans)
paper()
