"""Safe Locker Script"""
def locker():
    """Safe Locker Script"""
    safe = "H 4567"
    alpha = str(input())
    num = int(input())
    if alpha in safe and str(num) not in safe:
        print("safe locked - change digit")
    elif alpha not in safe and str(num) in safe:
        print("safe locked - change char")
    elif alpha in safe and str(num) in safe:
        print("safe unlocked")
    else:
        print("safe locked")
locker()
