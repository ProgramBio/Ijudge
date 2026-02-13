"""Progressive tax Script"""
def tax():
    """Progressive tax"""
    income = int(input())
    tax_cal = 0
    if 0 <= income <= 10000:
        tax_cal += income * 0.1
    if 10001 <= income <= 30000:
        tax_cal += 10000 * 0.1
        tax_cal += (income - 10000) * 0.15
    if 30001 <= income <= 60000:
        tax_cal += 10000 * 0.1
        tax_cal += 20000 * 0.15
        tax_cal += (income - 30000) * 0.2
    if income > 60000:
        tax_cal += 10000 * 0.1
        tax_cal += 20000 * 0.15
        tax_cal += 30000 * 0.2
        tax_cal += (income - 60000) * 0.25
    print(tax_cal)
tax()
