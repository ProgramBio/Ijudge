"""Fizz Buzz Script"""
def fizz():
    """Fizz Buzz"""
    n = int(input())
    out = 0
    while out < n:
        out += 1
        if not out % 3 and out % 5:
            print("Fizz")
        elif not out % 5 and out % 3:
            print("Buzz")
        elif not out % 3 and not out % 5:
            print("FizzBuzz")
        else:
            print(out)
fizz()
