"""Fibo"""
def fibo(n):
    """fibo script"""
    if not n or n == 1:
        return n
    else:
        return fibo(n - 1) + fibo(n - 2)
print(fibo(int(input())))
