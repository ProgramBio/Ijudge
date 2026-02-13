"""Clock Hands Script"""
def clock():
    """Clock Hands"""
    hours = int(input())
    mini = int(input())
    hours_deg = (hours * 30) + (mini * 0.5)
    mini_deg = mini * (360 / 60)
    if 0 <= (hours_deg - mini_deg) % 360 < 6:
        print("True")
    else:
        print("False")
clock()
