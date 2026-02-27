import json
def bubbleSort(list, last):
    tumleaw = 0
    comparison = 0
    while tumleaw < last:
        tumna = 0
        while True:
            if tumna + 1 >= last:
                tumleaw += 1
                print(list)
                break
            if list[tumna + 1] < list[tumna]:
                list[tumna], list[tumna + 1] = list[tumna + 1], list[tumna]
            tumna += 1
            comparison += 1
    print(f"Comparison times: {comparison}")


listt = input()
listt = json.loads(listt)
bubbleSort(listt,int(input()))