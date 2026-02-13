"""Remove Tag"""
def remove_tag(text):
    """Remove Tag Script"""
    result = ""
    inside_tag = False

    for char in text:
        if char == '<':
            inside_tag = True
        elif char == '>':
            inside_tag = False
            result += ' '
        elif not inside_tag:
            result += char

    words = result.split()

    return words
print(remove_tag(input()))
