# from CHONK.ChonkPPT4IT import Chonk  
import sys 
from pathlib import Path 

# allow Python to see CHONK folder 
sys.path.append(str(Path(__file__).resolve().parent.parent))

from CHONK.ChonkPPT4IT import Chonk 

# immutable --> capacity stays the same 
class Brick(Chonk): 
    def __init__(self, self_capacity=4): 
        super().__init__(self_capacity)
        self._size = 0 
        self._data = [None] * self._capacity 
    
    # this has to be nuked... 
    def yeet_in(self, value): 
        if self._size == self._capacity: 
            print("Du har nått gränsen av tuplen:s kapacitet, kan ej genomföra detta.")
            return None 
        else: 
            super().yeet_in(value) 
    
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

c = Brick(4)
print(c)

c.yeet_in(4)
c.yeet_in(5)
c.yeet_in(3)
c.yeet_in(5)
print(c)

c.yeet_in(54)
print(c)

c.yoink(1)
print(c)

