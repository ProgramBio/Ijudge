"""Chonk Rabbit Script"""
def rabbit():
    """Chonk Rabbit Script"""
    n = int(input())
    highestname = ""
    highestweight = 0
    highweight = 0
    for _ in range(n):
        name, weigh = input().split()
        weigh = int(weigh)
        if weigh > 15:
            highweight += 1
        if weigh > highestweight:
            highestname = name
            highestweight = weigh
    print(highweight)
    print(highestname, highestweight)
rabbit()
