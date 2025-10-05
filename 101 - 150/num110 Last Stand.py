"""Last Stand Script"""
def back():
    """Last Stand Script"""
    al = str(input())
    for i in range(len(al) - 1):
        if i and al[i + 1] in (",", "]"):
            print(al[i])
back()
