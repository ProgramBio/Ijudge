"""Dart Script"""
import math
def dart():
    """Dart Script"""
    n = int(input())
    xy = []
    score = 0
    for i in range(n):
        xy.append(str(input()).split(" "))
        x = int((xy[i])[0])
        y = int((xy[i])[1])
        distance = math.sqrt(math.pow(x, 2) + math.pow(y, 2))
        if distance <= 2:
            score += 5
        elif distance <= 4:
            score += 4
        elif distance <= 6:
            score += 3
        elif distance <= 8:
            score += 2
        elif distance <= 10:
            score += 1
    print(score)
dart()
