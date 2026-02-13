"""Day"""
def day():
    """Day Script"""
    d = int(input())
    m = int(input())
    find_n = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    aday = {3: "Monday", 4: "Tuesday", 5: "Wednesday", 6: "Thursday"
            , 7: "Friday" , 1: "Saturday", 2: "Sunday "}
    day_count = 0
    for i in range(m - 1):
        day_count += find_n[i]
    day_count += d
    find_ans = 0
    for i in range(day_count):
        if find_ans >= 7:
            find_ans = 1
        else:
            find_ans += 1
    print(aday[find_ans])
day()
