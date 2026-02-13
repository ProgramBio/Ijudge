"""Palindrome Script"""
def palindrome():
    """Palindrome Script"""
    num = int(input())
    word = str(input())
    result = ""

    for char in word:
        if 'a' <= char <= 'z':
            shifted = (ord(char) - ord('a') + num) % 26
            result += chr(ord('a') + shifted)
        elif 'A' <= char <= 'Z':
            shifted = (ord(char) - ord('A') + num) % 26
            result += chr(ord('A') + shifted)
        else:
            result += char

    print(result)
palindrome()
