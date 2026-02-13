"""test"""
def main(n):
    """test script"""
    ans = 0
    for i in range(1,n+1):
        ans += len(str(i))
    print(ans+n)
main(int(input()))