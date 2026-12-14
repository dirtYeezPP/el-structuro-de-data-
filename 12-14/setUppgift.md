# Övning 3: Skapa en ArraySet som ärver av ArrayList (eller vad du döpt din listklass till) 
## Syfte 
Ett set (mängd) lagrar unika element utan dubbletter och har ingen garanterad ordning. <br> 
Genom att ärva från ArrayList får du gratis hjälp med intern lagring och omskalning (_resize), samtidigt som du måste se till att dubbletter aldrig släpps in. 

### Regler och Arv 
* ArraySet ska ärva från ArrayList (class ArraySet(ArrayList):). 
* Samma regler för self._data gäller som i ArrayList. 
* Du får inte använda Pythons inbyggda set eller dict för att hålla koll på unika element – sökningen efter dubbletter ska ske i din klass. 

## Uppgiftsbeskrivning 
### 1. Konstruktor 
* __init__(self, initial_capacity=4) 
    - Anropar super().__init__(initial_capacity). 

### 2. Unika element vid insättning och ändring 
* add(self, value): Lägger till value endast om det inte redan finns i mängden. Returnera True om elementet lades till, och False om det redan fanns (då ska inget ändras). 
* append(self, value): Overrida så att den anropar self.add(value) (så att append beter sig säkert även om någon anropar den). 

### 3. Mängdoperationer och utskrift 
* contains(self, value) / __contains__(self, value): Returnerar True om value finns i mängden, annars False. 
* __str__(self): Returnerar en sträng på formatet "{1, 2, 3}" (eller "{}" om mängden är tom). 
* union(self, other_set): Skapar och returnerar en ny ArraySet som innehåller alla unika element från både self och other_set. 
* intersection(self, other_set): Skapar och returnerar en ny ArraySet som innehåller de element som finns 
i både self och other_set. 

 