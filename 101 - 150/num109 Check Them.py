"""Check Them Script"""
def ct():
    """Check Them Script"""
    al = input()
    al = al.replace("[", "").replace("]", "")
    al = al.split(", ")
    ans = 0
    for i in al:
        if not int(i) % 2:
            print(i)
            ans += 1
    if not ans:
        print("Nope")
ct()
