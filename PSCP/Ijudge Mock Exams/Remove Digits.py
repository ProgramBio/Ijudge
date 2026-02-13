"""Remove Digits"""
def digits(n):
    """Remove Digits Script"""
    count_al = len(n)
    num_list = []
    high_list = []
    highest = 0
    for i in range(0, count_al - 1, 2):
        num_list.append(int(n[i] + n[i + 1]))
    num_list.append(int(n[-1]))
    for i in num_list:
        if i > highest:
            highest = i
    high_list.append(highest)
    high_list.append(n[-1])
    high_list = "".join(map(str, high_list))
    ans = high_list[0]
    if high_list[-1] > ans:
        ans = high_list[-1]
    print(ans)
digits(str(input()))
