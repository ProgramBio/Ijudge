"""Missing Number"""
def mn():
    """Missing Number Script"""
    n = int(input())
    sett = set()
    settfull = set(range(0 , n + 1))
    for i in range(n):
        sett.add(int(input()))
        if 0 in sett:
            break
    nig = settfull ^ sett
    for i in nig:
        print(i)
mn()
