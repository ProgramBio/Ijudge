"""is_even"""
def is_even():
    """is_even script"""
    num = str(input())[-1]
    if num in ("0", "2", "4", "6", "8"):
        return True
    return False
print(is_even())
