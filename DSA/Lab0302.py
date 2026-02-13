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


def main():
    mylist = SinglyLinkedList()
    for _ in range(int(input())):
        mylist.insert_last(input())
    mylist.traverse()


main()
