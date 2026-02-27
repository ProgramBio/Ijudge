import json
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

            if list[current_item] < current_mini:
                current_mini = list[current_item]
                where_is_mini = current_item
            comparison += 1
            current_item += 1
    print(f"Comparison times: {comparison}")


listt = input()
listt = json.loads(listt)
selectionSort(listt,int(input()))