"""GQuuuuuuX Bowl"""
def gqux():
    """GQuuuuuuX Script"""
    text = input().upper()
    max_u = -1
    i = 0
    while i < len(text) - 2:
        if text[i] == 'G' and text[i+1] == 'Q':
            j = i + 2
            count_u = 0
            while j < len(text) and text[j] == 'U':
                count_u += 1
                j += 1
            if j < len(text) and text[j] == 'X':
                if count_u > max_u:
                    max_u = count_u
            i = j
        else:
            i += 1
    if max_u == -1:
        print("None")
    else:
        print(max_u)
gqux()
