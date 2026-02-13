"""BST Node"""


class BSTNode:
    def __init__(self, data: int = None):
        self.data = data
        self.left = None
        self.right = None


class BST:
   def __init__(self):
      self.root = None

   def insert(self, data):
        new_node = BSTNode(data)
        if self.root is None:
            self.root = new_node
            return
        current = self.root
        while True:
            if data < current.data:
                if current.left is None:
                    current.left = new_node
                    break
                else:
                    current = current.left
            else:
                if current.right is None:
                    current.right = new_node
                    break
                else:
                    current = current.right

   def preorder(self):
        def visit(node):
            if node is not None:
                print("-> " + str(node.data), end=" ")
                visit(node.left)
                visit(node.right)

        visit(self.root)
        print()

   def inorder(self):
        def visit(node):
            if node is not None:
                visit(node.left)
                print("-> " + str(node.data), end=" ")
                visit(node.right)

        visit(self.root)
        print()

   def postorder(self):
        def visit(node):
            if node is not None:
                visit(node.left)
                visit(node.right)
                print("-> " + str(node.data), end=" ")

        visit(self.root)
        print()

   def is_empty(self):
       if self.root is None:
           return True
       return False

   def traverse(self):
       if self.is_empty():
           print("This is an empty binary search tree.")
           return
       print("Preorder: ", end="")
       self.preorder()
       print("Inorder: ", end="")
       self.inorder()
       print("Postorder: ", end="")
       self.postorder()

   def find_max(self):
       if self.root is None:
            return None
       current = self.root
       while current.right is not None:
            current = current.right
       return current.data

   def find_min(self):
       if self.root is None:
            return None
       current = self.root
       while current.left is not None:
            current = current.left
       return current.data

   def delete(self, data):
        parent = None
        node = self.root

        while node is not None and node.data != data:
            parent = node
            if data < node.data:
                node = node.left
            else:
                node = node.right

        if node is None:
            print("Delete Error, "+str(data) +
                  " is not found in Binary Search Tree.")
            return None

        deleted_data = node.data

        if node.left is not None and node.right is not None:
            pred = node.left
            pred_parent = node
            while pred.right is not None:
                pred_parent = pred
                pred = pred.right
            node.data = pred.data
            node = pred
            parent = pred_parent
        child = None
        if node.left is not None:
            child = node.left
        else:
            child = node.right
        if parent is None:
            self.root = child
        elif parent.left == node:
            parent.left = child
        else:
            parent.right = child

   def isExist(self, n):
        self.check = False
        def visit(node, n):
            if node is None:
                return
            if node.data == n:
                self.check = True
            if node is not None:
                visit(node.left, n)
                visit(node.right, n)
        
        visit(self.root, n)
        print(self.check)

   def e2(self):
        def _height(node):
            if node is None:
                return -1 
            left_h = _height(node.left)
            right_h = _height(node.right)
            
            return 1 + max(left_h, right_h)
            
        return _height(self.root) + 1
       
            
def main():
  my_bst = BST()
  while 1:
    text = input()
    if text == "Done":
      break
    condition, data = text.split(": ")
    if condition == "I":
      my_bst.insert(int(data))
    elif condition == "D":
      my_bst.delete(int(data))
    else:
      print("Invalid Condition")
  print(my_bst.e2())

main()
