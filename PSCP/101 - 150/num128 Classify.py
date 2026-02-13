"""Classify"""
def classify():
    """Classify Script"""
    first_list = []
    check = 0
    anscount = 0
    x = 1
    while True:
        first_list.append(input())
        if first_list[check] == "END":
            break
        check += 1
    first_list.remove("END")
    print(first_list)
classify()
