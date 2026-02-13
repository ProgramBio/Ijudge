"""gcd script"""
def main(a, b):
    """gcd"""
    if not b:
        return a
    else:
        return main(b, a % b)

print(main(int(input()), int(input())))
