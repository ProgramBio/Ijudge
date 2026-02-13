"""Recommend Script"""
def recom():
    """Recommend"""
    W, H = map(int, input().split())
    M, N = map(int, input().split())
    X = list(map(int, input().split()))
    Y = list(map(int, input().split()))
    X = [0] + X + [W]
    Y = [0] + Y + [H]
    widths = [X[i+1] - X[i] for i in range(len(X)-1)]
    heights = [Y[i+1] - Y[i] for i in range(len(Y)-1)]
    areas = []
    M = N
    N = M
    for w in widths:
        for h in heights:
            areas.append(w*h)
    areas.sort(reverse=True)
    print(areas[0])
    print(areas[1])
recom()
