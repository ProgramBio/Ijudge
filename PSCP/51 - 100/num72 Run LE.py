"""Run Length Encoding Script"""
def length():
    """Run Length Encoding Script"""
    alpha = str(input())
    num = len(alpha)
    count = 1
    for i in range(num):
        if i != num - 1:
            if alpha[i] == alpha[i + 1]:
                count += 1
            else:
                print(str(count) + alpha[i], end = "")
                count = 1
    print(str(count) + alpha[i], end = "")
length()
