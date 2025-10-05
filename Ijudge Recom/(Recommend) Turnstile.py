"""Turnstile"""
def turnstile():
    """Turnstile Script"""
    now = "L"
    ans = 0
    while True:
        action = str(input())
        if action == "END":
            break
        if now == "L" and action == "C":
            now = "U"
        elif now == "U" and action == "P":
            now = "L"
            ans += 1
    print(ans)
turnstile()
