import json

def is_less(seat1, seat2):

    char1, num1 = seat1[0], int(seat1[1:])
    char2, num2 = seat2[0], int(seat2[1:])
    
    if char1 == char2:
        return num1 < num2

    return char1 < char2

def bubbleSort(list, last):
    comparison = 0
    current = 0
    tum = False
    
    while current <= last and not tum:
        walker = last
        tum = True
        
        while walker > current:
            comparison += 1

            if is_less(list[walker], list[walker - 1]):
                tum = False
                list[walker], list[walker - 1] = list[walker - 1], list[walker]
                
            walker -= 1
            
        current += 1
        print(list)
        
    print(f"Comparison times: {comparison}")

listt = input()
listt = json.loads(listt)
last_index = int(input())

bubbleSort(listt, last_index)