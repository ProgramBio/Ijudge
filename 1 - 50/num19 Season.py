"""Season Script"""
def season():
    """Season Script"""
    month = int(input())
    day = int(input())
    ss = "e"
    if month <= 3:
        ss = "winter"
        if not month % 3 and day >= 21:
            ss = "spring"
    elif month <= 6:
        ss = "spring"
        if not month % 3 and day >= 21:
            ss = "summer"
    elif month <= 9:
        ss = "summer"
        if not month % 3 and day >= 21:
            ss = "fall"
    elif month <= 12:
        ss = "fall"
        if not month % 3 and day >= 21:
            ss = "winter"
    print(ss)
season()
