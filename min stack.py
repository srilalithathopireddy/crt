class MinStack:

    def __init__(self):
        self.stack=[]
        self.Min_Stack=[]
        
    def push(self, value: int) -> None:
        self.stack.append(value)
        if not self.Min_Stack or self.stack[-1]<=self.Min_Stack[-1]:
            self.Min_Stack.append(value)
        
    def pop(self) -> None:
        if self.stack.pop()==self.Min_Stack[-1]:
            self.Min_Stack.pop()

    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        return self.Min_Stack[-1]
        


