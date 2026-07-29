import json
class Station():
    def __init__(self,name,city):
        self.name = name
        self.city = city
    def get_name(self):
        return self.name
    def get_city(self):
        return self.city
    
def findStations(wanted_city, all_station):
    isfinish = False
    set_wanted_city = set(wanted_city)
    greedy_station = all_station
    ans = []
    while not isfinish:
        maxi = float("-inf")
        best = []
        n = 0
        for i in greedy_station:
            name = i.get_name()
            city = i.get_city()
            set_city = set(city)
            if len(set_wanted_city & set_city) > maxi and len(set_wanted_city & set_city) > 0:
                maxi = len(set_wanted_city & set_city)
                best = [name, set_city, n]
            n += 1
        if not best:
            break
        set_wanted_city -= best[1]
        greedy_station.pop(best[2])
        ans.append(best[0])
        if not set_wanted_city or not greedy_station:
            isfinish = True

    print(sorted(ans))
                

def main():
    all_station = []
    city = input()
    city = json.loads(city)
    for _ in range(int(input())):
        station = json.loads(input())
        all_station.append(Station(station["Name"], station["Cities"]))

    findStations(city, all_station)
main()
