class FibonacciMaxCount:
    
    def __init__(self, input_list):
        self.input_list = input_list
        self.set_fib = set([0,1])
        self.a = 0
        self.b = 1
        self.max_count = max(input_list)
        self.action() 
    
    def __iter__(self):
        return self
    
    def __next__(self):
        self.a, self.b = self.b, self.a + self.b
        result = self.b
        return result
    
    def action(self):
        while (self.b <= self.max_count):
            self.set_fib.add(next(self))
        
        for i in self.input_list:
            if i in self.set_fib:
                print(i, end=' ')
    
FibonacciMaxCount([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 1]) 