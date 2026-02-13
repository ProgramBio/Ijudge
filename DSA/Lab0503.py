"""test"""
def main():
    """test script"""
    k=set(str(input()).replace("[", "").replace("]", "").split(", "))
    m=set(str(input()).replace("[", "").replace("]", "").split(", "))
    n=set(str(input()).replace("[", "").replace("]", "").split(", "))
    ans = k&m&n
    if ans:
        print(True)
    else:
        print(False)
main()