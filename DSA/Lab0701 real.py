import json

def insertionSort(lst, last):
    tumleaw = 1
    comparison = 0
    
    while tumleaw <= last:
        check = tumleaw
        key = lst[check]

        while check > 0:
            comparison += 1
            
            if key < lst[check - 1]:
                lst[check] = lst[check - 1]
                check -= 1
            else:
                break 

        lst[check] = key 

        print(lst)
        tumleaw += 1

    print(f"Comparison times: {comparison}")

listt = input()
listt = json.loads(listt)
last_index = int(input())

insertionSort(listt, last_index)