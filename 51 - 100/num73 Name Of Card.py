"""Name Of Card Script"""
def card():
    """Name Of Card"""
    name = input().upper()
    face_cards = {"A": "Ace", "J": "Jack", "Q": "Queen", "K": "King"}
    suits = {"D": "Diamonds", "H": "Hearts", "S": "Spades", "C": "Clubs"}

    if name.startswith("10"):
        rank = "10"
        suit = name[2] if len(name) > 2 else ""
    else:
        rank = name[0]
        suit = name[1] if len(name) > 1 else ""

    card_name = face_cards.get(rank, rank)
    suit_name = suits.get(suit, "Unknown")

    print(f"{card_name} of {suit_name}")
card()
