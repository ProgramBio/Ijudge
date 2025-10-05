"Diamond I"
def diamond():
    """Diamond Script"""
    row = int(input())
    column = int(input())
    column_list = []
    highest_point = 0
    sum_point = 0
    for i in range(row):
        column_list.append(str(input()).split(" "))
        column_list[i] = list(map(int, column_list[i]))
    for i in range(column):
        for x in range(row):
            sum_point += column_list[x][i]
        if sum_point > highest_point:
            highest_point = sum_point
        sum_point = 0
    print(highest_point)
diamond()
