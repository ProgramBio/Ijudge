"""i_hate"""
import json
def i_hate():
    """i_hate script"""
    my_list = json.loads(input())
    a = float("-inf")
    b = float("inf")
    avg = 0
    for i in my_list:
        if i > a:
            a = i
        if i < b:
            b = i
        avg += i
    avg /= len(my_list)
    ans = tuple([a, b, round(avg, 2)])
    return ans
print(i_hate())
