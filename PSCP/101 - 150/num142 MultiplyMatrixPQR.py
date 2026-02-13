"""MultiplyMatrixPQR"""
def mul():
    """MultiplyMatrixPQR Script"""
    p = int(input())
    q = int(input())
    r = int(input())
    first_list = []
    sec_list = []
    ans_list = []
    check = 0
    check_mul = 0
    for _ in range(p * q):
        first_list.append(int(input()))
    for _ in range(q * r):
        sec_list.append(int(input()))
    for _ in range(p):
        for i in range(q):
            print(first_list[check], end = " ")
            check += 1
        print()
    check = 0
    for _ in range(q):
        for i in range(r):
            print(sec_list[check], end = " ")
            check += 1
        print()
    check = 0
    print(first_list)
    print(sec_list)
    for i in range(p * r):
        frmul = 
        semul = 
        ans_list.append(i)
        check += 1
    check = 0
    print(ans_list)
    for i in range(p):
        for _ in range(r):
            print(ans_list[check], end = " ")
            check += 1
        print()
    check = 0
mul()
