class Item():
    def __init__(self, name, price, weight):
        self.name = name
        self.price = price
        self.weight = weight
    def get_name(self):
        return self.name
    def get_price(self):
        return self.price
    def get_weight(self):
        return self.weight
    def get_cost(self):
        return self.get_price()/self.get_weight()
  
def knapsack(itemList, amount):
    total = 0
    n = 0
    print(f"Knapsack Size: {amount} kg")
    print("===============================")

    while amount > 0:
        best = []
        item_index = None
        maxi = float("-inf")
        for item in itemList:
            name = item.get_name()
            price = item.get_price()
            weight = item.get_weight()
            cost = item.get_cost()
            if cost > maxi:
                best = [name, weight, price, cost]
                item_index = n
            maxi = best[3]
            n += 1

        if len(itemList) == 1:
            if weight > amount:
                break
        if len(itemList) == 0:
            break
        if amount - best[1] < 0:
            break
        print(f"{best[0]} -> {best[1]} kg -> {best[2]} THB")
        total += best[2]
        amount -= best[1]
        n = 0
        try:
            itemList.pop(item_index)
        except IndexError:
            print(":(")
        
        
    print(f"Total: {total} THB")

def main():
    items = []
    import json
    num_items = int(input())
    
    while num_items != 0:
        item_in = json.loads(input())
        items.append(Item(item_in['name'], item_in['price'], item_in['weight']))
        num_items = num_items - 1
        
    knapsack_capacity = float(input())
    knapsack(items, knapsack_capacity)

main()