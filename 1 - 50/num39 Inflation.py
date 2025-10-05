"""เงินเฟ้อ"""
def inflation():
    """เงินเฟ้อสคริป"""
    n = float(input())
    k = int(input())
    n = int(n * 100)
    for _ in range(k):
        n *= 10381
        n //= 10000
    nt = str(n)
    if n < 1:
        print("0.00")
    elif n < 100:
        print("0." + nt)
    else:
        print(nt[:-2] + "." + nt[-2:])
inflation()
