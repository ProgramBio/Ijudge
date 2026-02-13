"""Password Generator Script"""
def passgen():
    """Password Generator"""
    name = str(input())
    surname = str(input())
    age = int(input())
    countname = len(name)
    countsurname = len(surname)
    if countname >= 5 and countsurname >= 5:
        print(name[0:2],surname[-1],str(age)[-1],sep = "")
    else:
        print(name[0],age,surname[-1],sep = "")
passgen()
