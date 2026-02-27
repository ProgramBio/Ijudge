import json
def insertionSort(list, last):
    tumleaw = 1
    comparison = 0
    while tumleaw - 1 < last:
        check = tumleaw #ตัวแรกทำแล้วเสมอ
        while check > 0:
            if list[check] < list[check - 1]:
                list[check], list[check-1] = list[check-1], list[check]
                check -= 1
                comparison += 1
            else:
                tumleaw += 1
                print(list)
                comparison += 1
                break

    print(f"Comparison times: {comparison}")


listt = input()
listt = json.loads(listt)
insertionSort(listt,int(input()))