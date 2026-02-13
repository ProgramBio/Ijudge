"""BST Node"""
class BSTNode:
    def __init__(self, data: int=None):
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

def main():
  my_bst = BST()
  for i in range(int(input())):
    my_bst.insert(int(input()))
  my_bst.traverse()
  print("Max:", my_bst.find_max())
  print("Min:", my_bst.find_min())

main()
