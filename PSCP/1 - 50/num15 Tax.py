"""Passive Tax Script"""
def taxs():
    """Taxs"""
    income = int(input())
    ans = income * 0
    if 150000 >= income:
        ans = 0
    elif 300000 >= income > 150000:
        test = income - 150000
        ans = test * 0.05
    elif 500000 >= income > 300000:
        test = (income - 300000) * 0.1
        test2 = (300000 - 150000) * 0.05
        ans = test + test2
    elif 750000 >= income > 500000:
        test = (income - 500000) * 0.15
        test2 = (500000 - 300000) * 0.1
        test3 = (300000 - 150000) * 0.05
        ans = test + test2 + test3
    elif 1000000 >= income > 750000:
        test = (income - 750000) * 0.2
        test2 = (750000 - 500000) * 0.15
        test3 = (500000 - 300000) * 0.1
        test4 = (300000 - 150000) * 0.05
        ans = test + test2 + test3 + test4
    elif 2000000 >= income > 1000000:
        test = (income - 1000000) * 0.25
        test2 = (1000000 - 750000) * 0.2
        test3 = (750000 - 500000) * 0.15
        test4 = (500000 - 300000) * 0.1
        test5 = (300000 - 150000) * 0.05
        ans = test + test2 + test3 + test4 + test5
    elif 4000000 >= income > 2000000:
        test = (income - 2000000) * 0.3
        test2 = (2000000 - 1000000) * 0.25
        test3 = (1000000 - 750000) * 0.2
        test4 = (750000 - 500000) * 0.15
        test5 = (500000 - 300000) * 0.1
        test6 = (300000 - 150000) * 0.05
        ans = test + test2 + test3 + test4 + test5 + test6
    elif income > 4000000:
        test = (income - 4000000) * 0.35
        test2 = (4000000 - 2000000) * 0.3
        test3 = (2000000 - 1000000) * 0.25
        test4 = (1000000 - 750000) * 0.2
        test5 = (750000 - 500000) * 0.15
        test6 = (500000 - 300000) * 0.1
        test7 = (300000 - 150000) * 0.05
        ans = test + test2 + test3 + test4 + test5 + test6 + test7
    print(int(ans))
taxs()
