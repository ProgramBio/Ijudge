"""BTS MRT Script"""
def train():
    """BTS MRT Script"""
    day = str(input())
    age = float(input())
    height = float(input())
    result = ""
    if age < 14:
        if height < 90:
            result = "FREE"
        elif height <= 140 and day == "Children Day":
            result = "FREE"
        else:
            result = "PAY"
    elif age >= 60 and day == "Senior Day":
        result = "FREE"
    else:
        result = "PAY"
    print(result)
train()
