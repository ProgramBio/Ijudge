import json

def is_less(seat1, seat2):

    char1, num1 = seat1[0], int(seat1[1:])
    char2, num2 = seat2[0], int(seat2[1:])
    
    if char1 == char2:
        return num1 < num2

    return char1 < char2

def selectionSort(list, last):
    comparison = 0
    tumleaw = 0
    while tumleaw < last:
        current_item = tumleaw
        current_mini = list[tumleaw]
        where_is_mini = tumleaw
        while True:
            if current_item > last:
                list[tumleaw], list[where_is_mini] = current_mini, list[tumleaw]
                print(list)
                tumleaw += 1
                comparison -= 1
                break

            if is_less(list[current_item] , current_mini):
                current_mini = list[current_item]
                where_is_mini = current_item
            comparison += 1
            current_item += 1
    print(f"Comparison times: {comparison}")


listt = input()
listt = json.loads(listt)
selectionSort(listt,int(input()))