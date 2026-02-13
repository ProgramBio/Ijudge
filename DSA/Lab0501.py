"""test"""
def main(m):
    """test script"""
    ans = 0
    for i in range(1,m+1):
        ans += i
    return ans
print(main(int(input())))
