"""Sequence VII"""
def sequence():
    """Sequence Script"""
    n = int(input())
    line = 0
    num = 1
    space = (n - 1) * 3
    for _ in range(n):
        line += 1
        print(" " * space, end = "")
        space -= 3
        for _ in range(line):
            if num < line:
                if num < 10 :
                    print("0" + str(num), end = " ")
                else:
                    print(str(num), end = " ")
                num += 1
            else:
                if num < 10:
                    print("0" + str(num))
                else:
                    print(str(num))
                num = 1
sequence()
