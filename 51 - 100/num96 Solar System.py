"""Solar System Script"""
def solarsys():
    """Solar System Script"""
    s = input() + " "
    starts = ""
    ends = ""
    i = 0
    c = 0
    l = len(s)

    while i < l:
        while i < l and s[i] == " ":
            i += 1
        if i == l:
            break
        st = i
        while i < l and s[i] != " ":
            i += 1
        en = i - 1
        starts += ("00"+str(st))[-3:]
        ends += ("00"+str(en))[-3:]
        c += 1

    def w(n):
        return s[int(starts[n*3:n*3+3]):int(ends[n*3:n*3+3])+1]

    sun = 0
    while sun < c and w(sun) != "Sun":
        sun += 1

    left = sun
    right = c - sun - 1

    if not sun:
        print("Hot:", w(1))
        print("Cool:", w(c-1))
    elif sun == c - 1:
        print("Hot:", w(sun-1))
        print("Cool:", w(0))
    else:
        hot1, hot2 = w(sun-1), w(sun+1)
        if left == right:
            print("Hot:", hot1, hot2)
            print("Cool:", w(0), w(c-1))
        elif left > right:
            print("Hot:", hot1, hot2)
            print("Cool:", w(0))
        else:
            print("Hot:", hot1, hot2)
            print("Cool:", w(c-1))
solarsys()
