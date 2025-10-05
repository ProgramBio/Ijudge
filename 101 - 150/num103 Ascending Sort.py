"""Ascending Sort Script"""
def stardew():
    """Ascending Sort Script"""
    n = int(input())
    sett = []
    for _ in range (n):
        sett.append(int(input()))
    sett.sort()
    for i in range (n):
        print(sett[i])
stardew()
