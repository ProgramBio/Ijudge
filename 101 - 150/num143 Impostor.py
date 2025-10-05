"""Impostor"""
def amongus():
    """Impostor Script"""
    char_dict = {}
    died_char = []

    while True:
        inchar = str(input())
        if inchar == "Start":
            break
        inchar = inchar.replace("{", "").replace("}", "").replace(" ", "").replace('"', "")
        k, v = inchar.split(":")
        char_dict[k] = v

    while True:
        indead = str(input())
        if indead == "End":
            break
        died_char.append(indead)

    impostor_left = 0
    alive_list = []
    dead_list = []

    for color, role in char_dict.items():
        if color in died_char:
            dead_list.append((color, role))
        else:
            alive_list.append((color, role))
            if role == "Impostor":
                impostor_left += 1

    print(f"{impostor_left} Impostor Remains")
    print("***Alive***")
    for color, role in sorted(alive_list):
        print(f"{color} : {role}")
    print("***Dead***")
    for color, role in sorted(dead_list):
        print(f"{color} : {role}")
amongus()
