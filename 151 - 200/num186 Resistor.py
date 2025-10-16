"""Resistor Script"""
def resistor():
    """Resistor"""
    color = {"Black" : 0, "Brown" : 1, "Red" : 2, "Orange" : 3, "Yellow" : 4, "Green" : 5
             ,"Blue" : 6, "Purple" : 7, "Grey" : 8, "White" : 9 }
    color_multi = {"Black" : 1, "Brown" : 10, "Red" : 100, "Orange" : 1000
                   , "Yellow" : 10000, "Green" : 100000,"Blue" : 1000000
                   , "Purple" : 10000000, "Gold" : 0.1, "Silver" : 0.01 }
    color_tolerance = {"Brown" : 1, "Red" : 2, "Green" : 0.5
             ,"Blue" : 0.25, "Purple" : 0.10, "Grey" : 0.05, "Gold" : 5 , "Silver" : 10 }
    cl = []
    for _ in range(4):
        cl.append(str(input()).capitalize())
    try:
        simple_ans = (int(str(color[cl[0]]) + str(color[cl[1]]))) * color_multi[cl[2]]
        ans_list = []
        ans_list.append(simple_ans * (1 - (color_tolerance[cl[3]] / 100)))
        ans_list.append(simple_ans * (1 + (color_tolerance[cl[3]] / 100)))
        print(f"{ans_list[0]:.4f}")
        print(f"{ans_list[1]:.4f}")
    except KeyError:
        print("Error")
resistor()
