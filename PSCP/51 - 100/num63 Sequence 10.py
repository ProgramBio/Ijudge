"""Sequence X"""
def sequence():
    """Sequence Script"""
    n = int(input())
    negative_start = 0
    line_count = 0
    start = 0
    reverse_check = False
    max_line = 0
    for _ in range((n * 2) - 1):
        max_line += 1
        if line_count < n and not reverse_check:
            line_count += 1
            negative_start += 1
        else:
            reverse_check = True
            line_count -= 1
            negative_start -= 1
        for i in range(n):
            if start != n and i < n - line_count:
                print("  ", end = " ")
            else:
                start += 1
                if start < 10 and 1 < max_line < (n * 2) - 1:
                    print("0" + str(start), end = " ")
                elif max_line in (1, n * 2 - 1):
                    print("01")
                else:
                    print(str(start), end = " ")
        for x in range(negative_start - 1):
            if 1 < start - x - 1 < 10:
                print("0" + str(start - x - 1), end = " ")
            elif start - x - 1 == 1:
                print("01")
            else:
                print(str(start - x - 1), end = " ")
        start = 0
sequence()
