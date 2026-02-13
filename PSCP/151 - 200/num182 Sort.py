"""Xort Script"""
def xort_code():
    """NOt Xort Please No Restrict"""
    base_list = []
    while True:
        try:
            base_list.append(int(input()))
        except ValueError:
            break
    count_list = len(base_list)
    for _ in range(count_list):
        print(min(base_list))
        base_list.remove(min(base_list))
xort_code()
