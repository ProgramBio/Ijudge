"""Game"""
def meters():
    """Game Script"""
    a = int(input())
    b = int(input())

    if a < 0 or b < 0:
        print("Error")
        return

    if a % 3 == b % 3:
        print(a % 3)
    else:
        print("Error")

meters()
