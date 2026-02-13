"""Olypic"""
def olypic():
    """Olypic Script"""
    n = int(input())
    countries = []
    for _ in range(n):
        data = input().split()
        name = data[0]
        gold, silver, bronze = map(int, data[1:])
        total = gold + silver + bronze
        countries.append((name, gold, silver, bronze, total))
    countries.sort(key=lambda x: (-x[1], -x[2], -x[3], x[0]))
    rank = 1
    prev_medals = None

    for i, c in enumerate(countries):
        medals = (c[1], c[2], c[3])
        if medals != prev_medals:
            rank = i + 1
        print(rank, c[0], c[1], c[2], c[3], c[4])
        prev_medals = medals
olypic()
