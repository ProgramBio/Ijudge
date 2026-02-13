"""Singly Linked List"""


class DataNode:
    """Data Node"""

    def __init__(self, data=None):
        self.data = data
        self.next = None


class SinglyLinkedList:
    """Singly Linked List"""

    def __init__(self):
        self.count = 0
        self.head = None

    def traverse(self):
        if self.head is None:
            print("This is an empty list.")
            return
        else:
            current = self.head
            while current.next:
                print(current.data, "->", end=" ")
                current = current.next
            print(current.data)

    def insert_last(self, data):
        """insert last"""
        new_data = DataNode(data)
        if self.head is None:
            self.head = new_data
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_data
        self.count += 1

    def insert_front(self, data):
        """insert front"""
        new_data = DataNode(data)
        new_data.next = self.head
        self.head = new_data
        self.count += 1

    def insert_before(self, node, data):
        if self.head is None:
            print("Cannot insert,", node , "does not exist.")
            return

        if self.head.data == node:
            new_node = DataNode(data)
            new_node.next = self.head
            self.head = new_node
            self.count += 1
            return

        prev = self.head
        while prev.next:
            if prev.next.data == node:
                new_node = DataNode(data)
                new_node.next = prev.next
                prev.next = new_node
                self.count += 1
                return
            prev = prev.next
        print("Cannot insert,", node , "does not exist.")

    def delete(self, data):
        if self.head is None:
            print("Cannot delete,",data,"does not exist.")
            return

        if self.head.data == data:
            self.head = self.head.next
            self.count -= 1
            return

        prev = self.head
        while prev.next:
            if prev.next.data == data:
                prev.next = prev.next.next
                self.count -= 1
                return
            prev = prev.next
        print("Cannot delete,",data,"does not exist.")

def main():
  mylist = SinglyLinkedList()
  for _ in range(int(input())):
    text = input()
    condition, data = text.split(": ")
    if condition == "F":
      mylist.insert_front(data)
    elif condition == "L":
      mylist.insert_last(data)
    elif condition == "B":
      mylist.insert_before(*data.split(", "))
    elif condition == "D":
      mylist.delete(data)
    else:
      print("Invalid Condition!")
  mylist.traverse()

main()
