# from CHONK.ChonkPPT4IT import Chonk  
import sys 
from pathlib import Path 

# allow Python to see CHONK folder 
sys.path.append(str(Path(__file__).resolve().parent.parent))

from CHONK.ChonkPPT4IT import Chonk 

# immutable --> capacity stays the same 
class Brick(Chonk): 
    def __init__(self, items=None):
        super().__init__()
        if items is None: 
            return 
        try: 
            iter(items)
        except TypeError: 
            super().yeet_in(items)
            return 
        for item in items: 
            super().yeet_in(item) 
    
    def __setitem__(self, index, value):
        print("nuh uh")
        return None 
    
    def yeet_in(self, value): 
        print("Du kan inte genomföra detta på en tuple")
        return None 
    
    def scoot_over(self, index, value): 
        print("Du kan inte genomföra detta på en tuple")
        return None 
    
    def yoink(self, inedx=-1): 
        print("Du kan inte genomföra detta på en tuple")
        return None 
    
    def hunt_n_nuke(self, value): 
        print("Du kan inte genomföra detta på en tuple")
        return None  
    
    def clear(self): 
        print("Du kan inte genomföra detta på en tuple")
        return None
    
    def __str__(self): 
        items = ", ".join(repr(self._data[i]) for i in range(self._size))
        if self._size == 1: 
            items += ","
        return f"({items})"


c = Brick([1, 2])
b = Brick(2)
print(c)
print(b)

a = Brick([1, 2, 3, "hey", 6, "meow", 7])
print(a)