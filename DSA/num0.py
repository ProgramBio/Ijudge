"""Test"""
def main():
    """Test script"""
    listt = []
    for _ in range(4):
        listt.append(int(input()))
    listt.sort(reverse = True)
    listt.pop(3)
    ans = listt[0] + listt[1] + listt[2]
    return ans
print(main())
