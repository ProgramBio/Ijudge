"""Shabu Pro Script"""
def proshabu():
    """Shabu Pro Script"""
    x = int(input())
    y = int(input())
    a = int(input())
    z = int(input())
    if not z % x:
        print(int(((a * z) - ((z - y) * a))))
    else:
        print(int((a * z - (((z // x) * (x - y)) *a))))
proshabu()
