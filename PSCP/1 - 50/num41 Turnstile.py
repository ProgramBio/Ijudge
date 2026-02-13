"""Turnstile"""
def turnstile():
    """Turnstile Script"""
    save = ""
    ans = 0
    while True:
        n = input().upper()
        if n == "END":
            break
        if n == "P":
            if save == "C":
                ans += 1
            save = "P"
        elif n == "C":
            save = "C"
    print(ans)
turnstile()
