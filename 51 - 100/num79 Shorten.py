"""Shorten Script"""
def shorten():
    """Shorten Script"""
    result = ""
    first = True
    start = None
    prev = None
    while True:
        n = int(input())
        if n == -1:
            break

        if start is None:
            start = n
        elif n != prev + 1:
            segment = str(start) if start == prev else str(start) + "-" + str(prev)
            if not first:
                result += ", "
            result += segment
            start = n
            first = False

        prev = n

    if start is not None:
        segment = str(start) if start == prev else str(start) + "-" + str(prev)
        if not first:
            result += ", "
        result += segment

    print(result)
shorten()
