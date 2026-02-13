"""Doc"""
def is_hex():
    """a"""
    p = int(input())
    q = int(input())
    r = int(input())

    A = [int(input()) for _ in range(p * q)]
    B = [int(input()) for _ in range(q * r)]

    A_matrix = [A[i*q:(i+1)*q] for i in range(p)]
    B_matrix = [B[i*r:(i+1)*r] for i in range(q)]

    C = [[0]*r for _ in range(p)]

    for i in range(p):
        for j in range(r):
            for k in range(q):
                C[i][j] += A_matrix[i][k] * B_matrix[k][j]

    for row in C:
        print(*row)

is_hex()
