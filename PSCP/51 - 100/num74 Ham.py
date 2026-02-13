"""Hamming Script"""
def ham():
    """Hamming"""
    hamo = str(input())
    hamt = str(input())
    ans = 0
    for a, b in zip(hamo, hamt):
        if a != b:
            ans += 1
    print(ans)
ham()
