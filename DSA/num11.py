"""Stack"""
class ArrayStack:
    """Stack class"""
    def __init__(self):
        self.size = 0
        self.data = []

    def push(self, input_data):
        """Stack"""
        self.data.append(input_data)
        self.size +=1

    def pop(self):
        try:
            if self.size:
                self.size -= 1
                save = self.data[-1]
                self.data.pop(-1)
                return save
            else:
                print("Underflow: Cannot pop data from an empty list")
                return None
        except IndexError:
                    print("Underflow: Cannot pop data from an empty list")
                    return None
    
    def is_empty(self):
        if not self.size:
             return True
        else:
             return False
    
    def get_stack_top(self):
        if not self.size:
             print("Underflow: Cannot get stack top from an empty list")
             return None
        else:
             return self.data[:-1]
    
    def get_size(self):
        return self.size
    
    def print_stack(self):
        print(self.data)

    def go_wrong(self):
         self.wrong = True
         return self.wrong

    def get_stack(self):
        return self.data
            
m = int(input())
n = int(input())
name = ArrayStack()
for i in range(n):
    name.push(str(input()))
listt = []

for i in range(m):
    listt.append(ArrayStack())

count = 0
for i in range(n):
    if count == m:
        count = 0
    listt[count].push(name.pop())
    count += 1

for i in range(m):
     print(f"Group {i + 1}:", end = " ")
     num = 1
     for j in listt[i].data:
        if num == listt[i].get_size():
            print(j)
        else:
            print(j, end = ", ")
            num += 1