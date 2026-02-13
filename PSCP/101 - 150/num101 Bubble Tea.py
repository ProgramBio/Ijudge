"""Tea Script"""
def tea():
    """Tea Script"""
    bubble, num = input().split()
    cha, sweet, n = input().split()
    num = int(num)
    n = int(n)
    sumary = 0
    bubble_price = {"H": 5, "O": 3, "J": 2}
    tea_price = {
        "R": {"1": 12, "2": 18, "3": 25},
        "T": {"1": 15, "2": 20, "3": 30},
        "M": {"1": 10, "2": 15, "3": 20}
    }

    if bubble in bubble_price:
        sumary += bubble_price[bubble] * num

    if cha in tea_price and sweet in tea_price[cha]:
        sumary += tea_price[cha][sweet] * n
    print(sumary)
tea()
