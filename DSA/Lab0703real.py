import json
def bubbleSort(list, last):
    tumleaw = 0
    comparison = 0
    tum = False
    while tumleaw < last and not tum:
        tumna = last
        tum = True
        while True:
            if tumna <= tumleaw:
                tumleaw += 1
                break
            if list[tumna - 1] > list[tumna]:
                list[tumna], list[tumna - 1] = list[tumna - 1], list[tumna]
                tum = False
            comparison += 1
            tumna -= 1
        print(list)
    print(f"Comparison times: {comparison}")


listt = input()
listt = json.loads(listt)
bubbleSort(listt,int(input()))