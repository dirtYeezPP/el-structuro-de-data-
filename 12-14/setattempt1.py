# from CHONK.ChonkPPT4IT import Chonk  
import sys 
from pathlib import Path 

# allow Python to see CHONK folder again 
sys.path.append(str(Path(__file__).resolve().parent.parent))
from CHONK.ChonkPPT4IT import Chonk 

class Sack(Chonk): 
    def __init__(self, initial_capacity=4): 
        super().__init__(initial_capacity) 
        
    def _check_grade(self, value): 
        return value in self 
    
    # the inherited "append" function 
    def yeet_in(self, value): 
        self.throw_in(value)
    
    # add --> the real way to do it with sets in python
    def throw_in(self, value): 
        if self._check_grade(value): 
            print("Slow down bro, we only take special grades here") 
            return 
        super().yeet_in(value)
    
    def union(self, other): 
        pass 
    
    def intersection(self, other): 
        pass 
    
    def __str__(self): 
        items = ", ".join(repr(self._data[i]) for i in range(self._size))
        return f"{{{items}}}"


s = SACK()
s.yeet_in(5)
s.yeet_in(5)   # should print your message
s.yeet_in(7)
print(s)       # should show only one 5