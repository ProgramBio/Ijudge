def main(n):
    for i in range(1, n // 2):
        if not n % i:
            print(i)
main(int(input()))