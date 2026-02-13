"""Tic Tac Toe Script"""
def tic():
    """Tic Tac Toe Script"""
    a1 = input()
    a2 = input()
    a3 = input()
    a = a1[0]
    b = a1[1]
    c = a1[2]
    d = a2[0]
    e = a2[1]
    f = a2[2]
    g = a3[0]
    h = a3[1]
    i = a3[2]
    winner = ""
    if a == b == c and a != "-":
        winner = a
    elif d == e == f and d != "-":
        winner = d
    elif g == h == i and g != "-":
        winner = g
    elif a == d == g and a != "-":
        winner = a
    elif b == e == h and b != "-":
        winner = b
    elif c == f == i and c != "-":
        winner = c
    elif a == e == i and a != "-":
        winner = a
    elif c == e == g and c != "-":
        winner = c
    if winner == "O":
        print("O WIN")
    elif winner == "X":
        print("X WIN")
    else:
        print("DRAW")
tic()
