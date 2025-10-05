"""Fizz"""
def fizz():
    """Fizz Buzz Script"""
    num = int(input())
    n = 1
    while n <= num:
        if not n % 3 and n % 5:
            print("Fizz")
        elif n % 3 and not n % 5:
            print("Buzz")
        elif not n % 3 and not n % 5:
            print("FizzBuzz")
        else:
            print(n)
        n += 1
fizz()
