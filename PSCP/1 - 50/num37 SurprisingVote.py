"""SurprisingVote Script"""
def cheap():
    """SurprisingVote"""
    sumx = float(input())
    max_num = float(input())
    num = sumx - max_num
    num_2 = 0
    while num_2 < num:
        if num_2 < max_num:
            num_2 += 1
        else:
            num_2 = max_num
            break
    num_3 = num - num_2
    if max_num - num_3 > 2:
        print("Surprising")
    else:
        print("Not surprising")
cheap()
