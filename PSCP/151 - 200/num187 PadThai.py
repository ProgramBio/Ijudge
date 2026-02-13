"""Pad Thai Script"""
def pad():
    """Pad Thai"""
    pad_set = set()
    favor_set = set()
    absolute_set = {"Pad Thai Sauce", "Tofu", "Pickle Turnip", "Shrimp", "Bean Sprouts"
                ,"Noodle", "Chives", "Lime", "Egg", "Oil", "Peanuts"}
    absolutef_set = {"Sweet", "Sour", "Salty"}
    while True:
        pad_in = str(input())
        if pad_in == "Cook":
            break
        pad_set.add(pad_in)
    while True:
        favor_in = str(input())
        if favor_in == "End":
            break
        favor_set.add(favor_in)
    if len(pad_set - absolute_set) > 0:
        print("This is not Pad Thai!!!")
        return
    if len(absolute_set - pad_set) > 0:
        print("This is bad!")
        return
    if favor_set != absolutef_set:
        print("Not Bad...")
        return
    print("Delicious!")
pad()
