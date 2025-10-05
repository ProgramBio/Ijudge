"""Align Script"""
def align():
    """Align Script"""
    size = int(input())
    where = str(input())
    text = str(input())
    count = len(text)
    spaceleft = size - count
    if where == "left":
        print(text + (" " * spaceleft))
    elif where == "center" and not spaceleft % 2:
        print((" " * (spaceleft // 2)) + text + (" " * (spaceleft // 2)))
    elif where == "center" and spaceleft % 2:
        print((" " * ((spaceleft // 2) + 1)) + text + (" " * (spaceleft // 2)))
    elif where == "right":
        print((" " * spaceleft) + text)
align()
