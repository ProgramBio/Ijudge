"""Temp Calculator Script"""
def temp():
    """Temp Calculator Script"""
    intemp = float(input())
    inal = input().strip().upper()
    outal = input().strip().upper()
    tempset = {"C", "F", "K", "R"}
    if inal not in tempset or outal not in tempset:
        print("Error")
        return
    if inal == outal:
        print(f"{intemp:.2f}")
        return
    if inal == "C":
        c = intemp
    elif inal == "F":
        c = (intemp - 32)* 5 / 9
    elif inal == "K":
        c = intemp - 273.15
    elif inal == "R":
        c = (intemp - 491.67) * 5 / 9
    else:
        print("Error")
        return
    if outal == "C":
        result = c
    elif outal == "F":
        result = c * 9 / 5 + 32
    elif outal == "K":
        result = c + 273.15
    elif outal == "R":
        result = (c + 273.15) * 9 / 5
    else:
        print("Error")
        return
    print(f"{result:.2f}")
temp()
