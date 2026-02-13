"""Christmas Light Script"""
def light():
    """Christmas Light"""
    first = str(input()).capitalize()
    many = int(input())
    time = 0
    if first in {"R", "Red"}:
        go = 1
    elif first in {"G", "Green"}:
        go = 2
    elif first in {"B", "Blue"}:
        go = 3
    else:
        print("Error")
        return
    while time < many:
        time += 1
        if go == 1:
            print("Red", end = " ")
            go += 1
        elif go == 2:
            print("Green", end = " ")
            go += 1
        elif go == 3:
            print("Blue", end = " ")
            go = 1
light()
