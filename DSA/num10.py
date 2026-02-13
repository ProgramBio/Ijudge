"""Stack"""
class ArrayStack:
    """Stack class"""
    def __init__(self, size, data):
        self.size = len(data)
        self.data = data

    def push(self, input_data):
        """Stack"""
        try:
            if input_data.isdigit():
                input_data = int(input_data)
            elif input_data.replace(".", "", 1).isdigit():
                input_data = float(input_data)
        except (TypeError, ValueError, ArithmeticError, AttributeError):
                    pass
        finally:
            self.data.append(input_data)
            self.size += 1
    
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
    def is_parentheses_matching(self):
        """()"""
        n = 0
        font = 0
        back = 0
        count = len(self.data)
        wrong = False
        for i in self.data:
            n += 1
            if i == "(":
                font += 1
                STACK_.push(i)
                if count == n:
                    wrong = True
            elif i == ")":
                back += 1
                STACK_.pop()
                if 1 == n:
                    wrong = True
        if font != back or wrong:
            print("Parentheses in", self.data ,"are unmatched")
            return False
        else:
            print("Parentheses in", self.data ,"are matched")
            return True
            
STACK_ = ArrayStack(0, [])
inp = ArrayStack(0, str(input()))
print(inp.is_parentheses_matching())