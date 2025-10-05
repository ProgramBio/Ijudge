"""T-score Script"""
import math
def tscore():
    """T-score"""
    n = int(input())
    m = int(input())
    listt = []
    allpow2 = 0
    for i in range(n):
        listt.append(int(input()))
        allpow2 += listt[i] ** 2
    avg = sum(listt) / n
    bruh = math.sqrt(((n * allpow2) - (sum(listt) ** 2)) / n * (n - 1))
    for i in range(n):
        z = (listt[i] - avg) / bruh
        print(50 + 10 * z)
tscore()
