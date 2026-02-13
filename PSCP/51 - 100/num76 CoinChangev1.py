"""CoinChangev1 Script"""
def key():
    """CoinChangev1 Script"""
    moneys = int(input())
    coins = 0
    while True:
        if moneys - 25 >= 0:
            moneys -= 25
            coins += 1
        elif moneys - 10 >= 0:
            moneys -= 10
            coins += 1
        elif moneys - 5 >= 0:
            moneys -= 5
            coins += 1
        elif moneys - 1 >= 0:
            moneys -= 1
            coins += 1
        else:
            break
    print(coins)
key()
