"""Pig"""
def pig():
    """Pig Script"""
    pair = int(input())
    weight = list(map(int, input().split(" ")))
    sett = []
    for i in range(pair):
        n1 = weight[2 * i]
        n2 = weight[2 * i + 1]
        sett.append(max(n1 ,n2))
    eq = " + ".join(map(str, sett))
    ans = sum(sett)
    if pair == 1:
        print(ans)
    else:
        print(f"{eq} = {ans}")
pig()
