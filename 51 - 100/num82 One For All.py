"""One For All Script"""
def oneforall():
    """113 Script"""
    n = int(input())
    ans = ""
    for i in range(n):
        name = str(input())
        if not (i + 1) % 2 and i + 1 != n:
            ans += str(name + ("-" * (i + 1)))
        elif (i + 1) % 2 and i + 1 != n:
            ans += str(name + ("*" * (i + 1)))
        else:
            ans += str(name + "_")
    if n > 0:
        print(ans + str(n))
oneforall()
