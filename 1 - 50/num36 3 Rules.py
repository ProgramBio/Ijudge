"""อยากได้ถูกๆ"""
def cheap():
    """เอามาาาา"""
    n = int(input())
    ans = float("inf")
    pans = 0
    wans = 0
    for _ in range(n):
        price = float(input())
        weigh = float(input())
        avg = price / weigh
        if avg < ans or (avg == ans and price < pans):
            ans = avg
            pans = price
            wans = weigh
    print(f"{pans:.2f}", f"{wans:.2f}")
cheap()
