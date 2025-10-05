"""Frame Script"""
def frame():
    """Frame Script"""
    alpha = str(input())
    count = len(alpha)
    print(("*"*count),"**", sep = "")
    print("*", alpha, "*", sep = "")
    print(("*"*count),"**",sep = "")
frame()
