"""Leap Year Script"""
def year():
    """Leap Year"""
    pee = int(input())
    if not pee % 4 and pee % 100:
        print(pee,"is a leap year.")
    elif not pee % 100:
        if not pee % 400:
            print("is a leap year.")
        else:
            print(pee,"is not a leap year.")
    else:
        print(pee,"is not a leap year.")
year()
