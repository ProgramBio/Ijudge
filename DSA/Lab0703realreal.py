import json
def bubbleSort(list, last):
    comparison = 0
    current = 0
    tum = False
    while current <= last and not tum:
        walker = last
        tum = True
        while walker > current:
            comparison += 1
            if list[walker] < list[walker - 1]:
                tum = False
                list[walker], list[walker - 1] = list[walker - 1], list[walker]
            walker -= 1
        current += 1
        print(list)
    print(f"Comparison times: {comparison}")


listt = input()
listt = json.loads(listt)
bubbleSort(listt,int(input()))