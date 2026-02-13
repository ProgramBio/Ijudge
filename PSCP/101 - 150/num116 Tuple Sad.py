"""Tuple Sad Life Script"""
def sad():
    """Tuple Sad Life"""
    alin = tuple(input().split(" "))
    find = input()
    for _ in range(alin.count(find)):
        for i in range(alin.count(find)):
            if i != alin.count(find) - 1:
                print(alin.index(find), end = " ")
            else:
                print(alin.index(find))
sad()
