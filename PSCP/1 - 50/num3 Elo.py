"""Elo Calculator Script"""
def elo():
    """Elo Calculator Script"""
    ra = int(input())
    rb = int(input())
    alpha = str(input()).capitalize()
    ans = 1 / (1 + 10**((rb - ra)/400))
    if alpha == "B":
        ans = 1 - ans
    print(f"{ans:.2f}")
elo()
