import json
def selectionSort(list, last):
    comparison = 0
    for i in range(last):
        mini = i
        for j in range(i+1, last+1):
            comparison += 1
            if list[j] < list[mini]:
                mini = j
        list[i] , list[mini] = list[mini], list[i]
        print(list)
    print(f"Comparison times: {comparison}")


listt = input()
listt = json.loads(listt)
selectionSort(listt,int(input()))