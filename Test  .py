def main():
    D = int(input())
    d = int(input())
    D /=2
    d/=2
    a = (3.1416 * D * D) - (3.1416 * d * d)
    b = (2 * 3.1416 * D) + (2 * 3.1416 * d)
    print(f"{a:.4f}")
    print(f"{b:.4f}")
main()
