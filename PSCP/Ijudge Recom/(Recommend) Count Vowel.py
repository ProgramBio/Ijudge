"""Count Vowel"""
def count():
    """Count Vowel Script"""
    n = int(input())
    alpha = ""
    for _ in range(n):
        alpha += str(input())
    allihave = len(alpha)
    alpha = alpha.replace("A", "")
    alpha = alpha.replace("E", "")
    alpha = alpha.replace("I", "")
    alpha = alpha.replace("O", "")
    alpha = alpha.replace("U", "")
    ans = allihave - len(alpha)
    print(ans)
count()
