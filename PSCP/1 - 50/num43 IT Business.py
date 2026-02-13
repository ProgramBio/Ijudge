"""IT Business"""
def business():
    """Business Script"""
    acc = float(input())
    have = float(input())
    error_count = 0

    while error_count < 3:
        try:
            raw = input()
        except EOFError:
            break
        if raw == "end":
            break

        sep = raw.find(' ')
        if sep == -1:
            error_count += 1
            continue

        action = raw[:sep]
        try:
            money = float(raw[sep+1:])
        except ValueError:
            error_count += 1
            continue

        if action == "D" and have >= money:
            have -= money
            acc += money
            error_count = 0
        elif action == "W" and acc >= money:
            acc -= money
            have += money
            error_count = 0
        else:
            error_count += 1

    print(f"{acc:.2f}")
    print(f"{have:.2f}")
business()
