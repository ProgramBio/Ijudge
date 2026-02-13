"""Line Sorting Script"""
def back():
    """Line Sorting Script"""
    n = int(input())
    listt = []
    for i in range(n):
        listt.append(str(input()))
    listt.sort(key = len)
    for i in range(n):
        print(listt[i])
back()
