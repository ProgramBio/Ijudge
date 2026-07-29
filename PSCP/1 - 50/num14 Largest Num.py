"""Find Largest Number From 3 Number Script"""
def main():
    """Find Largest Number From 3 Number Script"""
    a = input()
    b = input()
    c = input()
    if a.isdigit() and b.isdigit() and c.isdigit():
        x1 = a + b + c
        x2 = a + c + b
        x3 = b + a + c
        x4 = b + c + a
        x5 = c + a + b
        x6 = c + b + a
    y = x1
    if int(x2) > int(y):
        y = x2
    if int(x3) > int(y):
        y = x3
    if int(x4) > int(y):
        y = x4
    if int(x5) > int(y):
        y = x5
    if int(x6) > int(y):
        y = x6
    if not int(y):
        print(0)
    else:
        print(y)
main()

def num(a,b,c):
    print(a)


a = input()
b = input()
c = input()
print(num(a,b,c))