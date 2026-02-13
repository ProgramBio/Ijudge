"""BloodDonation"""
def booddonation():
    """BloodDonation Script"""
    age = int(input())
    weight = int(input())
    time = int(input())
    accept = True
    if age == 17 or 70 >= age >= 60:
        douaccept = str(input())
        accept = douaccept == "True"
    if weight < 45 or age <= 16 or age > 70:
        accept = False
    if not time and age > 55:
        accept = False
    if accept is True:
        print("Yes")
    else:
        print("No")
booddonation()
