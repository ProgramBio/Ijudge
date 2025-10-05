"""Century Script"""
import math
def century():
    """Century"""
    n = int(input())
    for _ in range(n):
        era, year_str = input().split()
        try:
            year = int(year_str)
        except ValueError:
            print("ERROR")
            continue

        if era == "B.E.":
            ad_year = year - 543
        elif era == "A.D.":
            ad_year = year
        else:
            print("ERROR")
            continue

        if ad_year <= 0:
            print("ERROR")
        else:
            print(math.ceil(ad_year / 100))
century()
