"""Combine Color Script"""
def colorcombine():
    """Combine Color Script"""
    color1 = input("").capitalize()
    color2 = input("").capitalize()
    colors = {color1,color2}
    valid_colors = {"Red", "Yellow", "Blue"}
    if color1 not in valid_colors or color2 not in valid_colors:
        print("Error")
        return
    if colors == {"Red","Yellow"}:
        print("Orange")
    elif colors == {"Red","Blue"}:
        print("Violet")
    elif colors == {"Blue","Yellow"}:
        print("Green")
    elif color1 == color2:
        print(color1)
    else:
        print("Error")

colorcombine()
