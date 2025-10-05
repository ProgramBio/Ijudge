"""GCD_N"""
import math
def gcn():
    """GCN_N Script"""
    n = int(input())
    n2 = n
    num = []
    while n2 > 0:
        n2 -= 1
        num.append(int(input()))
    ans = num[0]
    for i in range(n):
        ans = math.gcd(num[i],num[i-1])
    print(ans)
gcn()
