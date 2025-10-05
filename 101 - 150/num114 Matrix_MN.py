"""Matrix_MN Script"""
def matrix():
    """Matrix_MN Script"""
    m = int(input())
    n = int(input())
    listt = []
    line = 1
    for i in range(m * n):
        listt.append(int(input()))
    for _ in range(m):
        for i in range(n):
            if i + 1 != n:
                print(listt[line - 1], end = " ")
            else:
                print(listt[line - 1])
            line += 1
matrix()
