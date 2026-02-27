import json

def is_less(seat1, seat2):
    char1, num1 = seat1[0], int(seat1[1:])
    char2, num2 = seat2[0], int(seat2[1:])
    if char1 == char2:
        return num1 < num2
    return char1 < char2

def insertionSort(list, last):
    tumleaw = 1
    comparison = 0
    
    while tumleaw - 1 < last:
        check = tumleaw # ตัวแรกทำแล้วเสมอ
        
        while check > 0:
            comparison += 1
            
            if is_less(list[check], list[check - 1]):
                list[check], list[check-1] = list[check-1], list[check]
                check -= 1
            else:
                break
                
        print(list)
        tumleaw += 1

    print(f"Comparison times: {comparison}")

listt = input()
listt = json.loads(listt)
last_index = int(input())

insertionSort(listt, last_index)