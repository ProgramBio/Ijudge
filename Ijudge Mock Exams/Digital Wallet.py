"""Digital Wallet"""
def meters():
    """Digital Wallet Script"""
    name = input()
    native = input().strip()
    house = input().strip()
    age = float(input())
    income = float(input())
    deposit = float(input())

    if (native == "Yes" or native == "True") and (house == "Yes" or house == "True"):
        if age >= 16:
            if income <= 840000:
                if deposit <= 500000:
                    print("Congratulations! " + name + " is qualified to receive a digital wallet amount of 10,000 baht, sponsored by all taxpayers in Thailand.")
                    return
    print("Unfortunately, " + name + " is not qualified.")
meters()
