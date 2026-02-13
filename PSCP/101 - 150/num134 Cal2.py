"Calculator"
def calculator():
    """Calculator Script"""
    n = int(input())

    if n == 1:
        print(1)
    else:
        total_digits = 0
        start = 1
        length = 1
        while start * 10 <= n:
            total_digits += 9 * start * length
            start *= 10
            length += 1
        total_digits += (n - start + 1) * length
        total_presses = total_digits + (n - 1) + 1
        print(total_presses)
calculator()
