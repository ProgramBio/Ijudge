import json

def coinPrinter(in_amount, in_coin):
    coin = 0
    print("Coin exchange result:")
    for i in in_coin:
        print(f"  {i} baht = {in_coin[i]} coins")
        coin += in_coin[i]
    print(f"Number of coins: {coin}")

in_amount = int(input())
in_coin = input()
in_coin = json.loads(in_coin)

coinPrinter(in_amount, in_coin)
