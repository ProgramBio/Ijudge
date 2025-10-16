"""Best_Before"""
def bb():
    """Best_Before Script"""
    date_list = []
    isddmmyy = True
    ismmddyy = True
    for _ in range(int(input())):
        date_list.append(str(input()))
    for i in date_list:
        if int(i[:2]) > 12 and int(i[2:4]) <= 12:
            ismmddyy = False
        elif int(i[:2]) <= 12 and int(i[2:4]) > 12:
            isddmmyy = False
    if isddmmyy and not ismmddyy:
        print("ddmmyy")
    elif not isddmmyy and ismmddyy:
        print("mmddyy")
    else:
        print("no clue")
bb()
