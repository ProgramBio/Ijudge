"""RectangleArea"""
def recarea():
    """RectangleArea Script"""
    try:
        x, y, w, l = map(int, input().split())
        xt, yt, wt, lt = map(int, input().split())
    except ValueError:
        print("Input error: Please enter 4 integers separated by space.")
        return

    if x + w <= xt or xt + wt <= x or y + l <= yt or yt + lt <= y:
        print("no overlapping")
        return

    overlap_w = min(x + w, xt + wt) - max(x, xt)
    overlap_l = min(y + l, yt + lt) - max(y, yt)
    area = overlap_w * overlap_l
    print(area)
recarea()
