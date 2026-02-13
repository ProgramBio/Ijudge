"""iPhone Script"""
def iphone():
    """iPhone"""
    mini = {"128 GB" : 25900, "256 GB" : 29900, "512 GB" : 37900}
    normal = {"128 GB" : 29900, "256 GB" : 33900, "512 GB" : 41900}
    pro = {"128 GB" : 38900, "256 GB" : 42900, "512 GB" : 50900, "1 TB" : 58900}
    promax = {"128 GB" : 42900, "256 GB" : 46900, "512 GB" : 54900, "1 TB" : 62900}
    phone = str(input())
    mem = str(input())
    try:
        if phone == "iPhone 13 mini":
            print(mini[mem])
        elif phone == "iPhone 13":
            print(normal[mem])
        elif phone == "iPhone 13 Pro":
            print(pro[mem])
        elif phone == "iPhone 13 Pro Max":
            print(promax[mem])
        else:
            print("Not Available")
    except KeyError:
        print("Not Available")
iphone()
