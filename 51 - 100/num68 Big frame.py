"""Frame Script"""
def frame():
    """Frame Script"""
    n1 = str(input()).rstrip()
    n2 = str(input()).rstrip()
    n3 = str(input()).rstrip()
    n4 = str(input()).rstrip()
    n5 = str(input()).rstrip()
    maxinum = max(len(n1), len(n2), len(n3), len(n4), len(n5))
    for i in range(7):
        if not i or i == 6:
            print("*" * (maxinum + 4))
        elif i == 1:
            print("*", n1 , " " * (maxinum - len(n1)) + "*")
        elif i == 2:
            print("*", n2 , " " * (maxinum - len(n2)) + "*")
        elif i == 3:
            print("*", n3 , " " * (maxinum - len(n3)) + "*")
        elif i == 4:
            print("*", n4 , " " * (maxinum - len(n4)) + "*")
        elif i == 5:
            print("*", n5 , " " * (maxinum - len(n5)) + "*")
frame()
