"""Duplicate I"""
m = []
n = []
anslist = []
NUP = 0
def dupe(num):
    """Duplicate I Script"""
    for _ in range(num):
        if not NUP:
            m.append(int(input()))
        else:
            n.append(int(input()))
inm = int(input())
inn = int(input())
dupe(inm)
NUP += 1
dupe(inn)
for i in max(m, n):
    if min(m, n).count(i):
        anslist.append(i)
anslist.sort(reverse = True)
if not anslist:
    print("Nope")
for i in anslist:
    print(i)
