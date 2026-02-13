"""Diginity Script"""
def diginity():
    """Diginity Script"""
    while True:
        num = int(input())
        if not num:
            break
        while len(str(num)) > 1:
            test = 0
            for i in str(num):
                test += int(i)
            num = test
        print(num)
diginity()
