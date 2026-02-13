"""GCD_2"""
def gcd():
    """GCD_2 Script"""
    a = int(input())
    b = int(input())

    while b:
        a, b = b, a % b

    print(abs(a))
gcd()
