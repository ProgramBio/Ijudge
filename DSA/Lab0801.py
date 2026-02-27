import json

def coinExchange(amount, coinList):
    newamount = amount
    tenc = coinList["10"]
    fivec = coinList["5"]
    twoc = coinList["2"]
    onec = coinList["1"]
    numc = 0
    while newamount > 0:
        if newamount >= 10 and tenc > 0:
            tenc -= 1
            newamount -= 10
            numc += 1
        elif newamount >= 5 and fivec > 0:
            fivec -= 1
            newamount -= 5
            numc += 1
        elif newamount >= 2 and twoc > 0:
            twoc -= 1
            newamount -= 2
            numc += 1
        elif newamount >= 1 and onec > 0:
            onec -= 1
            newamount -= 1
            numc += 1
        else:
            print(f"Amount: {amount}")
            print("Coins are not enough.")
            return
    print(f"Amount: {amount}")
    print("Coin exchange result:")
    print(f"  10 baht = {coinList["10"] - tenc} coins")
    print(f"  5 baht = {coinList["5"] - fivec} coins")
    print(f"  2 baht = {coinList["2"] - twoc} coins")
    print(f"  1 baht = {coinList["1"] - onec} coins")
    print(f"Number of coins: {numc}")

amount = int(input())
dictt = input()
dictt = json.loads(dictt)

coinExchange(amount, dictt)