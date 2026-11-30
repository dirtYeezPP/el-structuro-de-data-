# TUPLES 
tuples är immutable, det går inte att förändra värdena. 
Vi kan hämta värden och läsa alla index, men det går inte att förändra det. 
Ingen insert, append, delete. 

Ex: 
Inloggningssystem och man har 3 nivår 
admin 
användare login 
gäst 

man skall inte kunna vara något mer, då kan det vara lämpligt att ha en tuple. 
det går då ej att råka ändra något. 

Om jag vet att det inte skall finnas något annat eller ändras, lägg det inte i en lista. 

En tuple kan då passa bra, exempelvis veckodagar. Kolla att allt finns. 
Finns den där så är det ju kopplat till det som behövs. 
Det typ en const, men det är ju en variabel. Det är ingen data struktur, 
men tuples är en data struktur. 

### latin 
7 - sept --> 9 onde månad 
8 - oct - 10 månad 
9 - nov - 11 månad 
10 - dec - 12 månad 
det var liksom så att allting ändrades. Dvs de hade ett bra system men 
NÅGON (julius ceasar ex) ville ha sin egna jävla månad. 
De fuckade upp systemet liksom. 
senare kommer då någon annan, och vill ocksp ha en egen månad. 
FUCK THE SYSTEM sa de alltså
Kejsar Augustus grrr


### back to the stuff? 

men sannolikheten att vi lägger till en månad är INTE noll. 
Det har ju hänt tidigare, så det kan ju hända igen. Då systemet redan är fucked. 

MEN 

immutable - oföränderlig (går ej att ändra). 

men 
vad vill vi ha? en tuple klass i pyton. 
vi låtsas att den som finns inte finns. 
vi ska skapa en egen. 
MEN många grejer i list klassen funkar ju bra hit. Ex. skapa en. 
hämta värden. det finns ju i vår föregående klass. Det kan vi ärva. 
Men problemet är att list klassen har insert.. add.. 
de måste omhändertas där. Om man ärver, så måste vi overridea, 
skriva en funktion append och se till att den funkar på ett annat sätt. 
exempelvis skriver ut att detta inte går, liksom feedback till användaren. 

Ett gäng som finns skall vi återanvända, alla vi kan, men de vi inte ska ha skall vi overridea med annan funktionalitet. 

Om vi nu kommer på under tiden att en tuple kan göra något som list klassen inte har, 
lägg till det i list klassen, kolla så att det funkar där och sedan kolla att det 
funkar i tuplen. 

nästa steg är liksom en till klass som är baserad på list klassen. 
sets. 

### set 
man kan ändra och allt sånt. men det är bland annat att alla element är unika, 
får inte finnas dubletter. 

dictionary 
typ som en associative array 
där får vi fråga oss, det måste ha en nyckel och så... var ska vi ärva ifrån? 
vad är den mest lik? 

tuple kommer ligga liute för sig. det liknar ett set men även en lista. 

desto bättre list klassen är, desto bättre kommer alla andra att bli. 


han är så sur över mina namn HAHAHHAHA 
"nu får du se hur jobbigt det är"
"JAHA NU SKA DU ÄNDRA DEM!? INTE NÄR DU SKICKAR IN DE TILL MIG??! Ja nej då måste de ju heta Bazooka eller vafan det var" 
HAHHAHAHAH 
HAN ÄR SÅ ROLIG. 



## INFO OM KLASSEN CHONK OCH DESS FUNKTIONER 
**init** --> tar in initial capacity 
**_check_cap** --> en intern funktion som kollar om kapaciteten som tas in är valid. 
**_resize** --> intern funktion för att kunna ändra storleken av kapacitet. 
**_check_chonk_index** --> drar in en index och kollar om det är en valid input, i.e. vid inskrivning av index inom *spot*. 
**_check_n_bulk** --> intern funktion som kollar om kapaciteten överskrids och därmed gör kapaciteten större. 
**_check_n_cut** --> en intern funktion som ser om en viss gräns av kapaciteten är använd, och därmed gör kapaciteten mindre eftersom majoriteten inte används. 
**__getitem__** --> Funktion som tillåter syntax med []
**__setitem__** --> Funkton som tillåter syntax med [] vid tillägg av värden. 
**__len__** --> funktion som tillåter syntax med 'len()'. 
**__add__** --> Funktion som tillåter instanser att acceptera en lista som argument. (double check this. )
**yeet_in** --> Funktion som tilläger ett värde och förstorar storleken. 
**peek** --> funktion som returnerar värdet i slutet av arrayen. 
**spot** --> Funktion som returnerar värdet inom ett givet index. 
**scoot_over** --> Funktion som insertar ett givet värde på specifierad index. 
**yoink** --> Funktion som tillåter att ta bort ett värde, om inget är angivet är default det sista i arrayen. 
**hunt_n_nuke** --> Tar bort ett givet värde från arrayen. 
**is_chunky** --> Kollar om arrayen är tom (rättare sagt inte tom). 
**chunk_size** --> Funktion som returnerar storleken av arrayen. 
**__str__** --> Funktion som tillåter oss att printa. 

## LETS GOOO 
 Source - https://stackoverflow.com/a/41276151
 Posted by Right leg, modified by community. See post 'Timeline' for change history
 Retrieved 2026-11-30, License - CC BY-SA 3.0


### SOME INTAKE FROM PREVIOUS LESSONS 
arv i pyton klass yes 
``` py 
class Animal:
    def __init__(self, name, age):
        self.name = name 
        self.age = age 

    def __str__(self):
        return(f"Animal named: {self.name}, is {self.age} years old.")
    def sound(self): 
        print(f"raaaaaawr")
    def description(self): 
        print(f"Animal with name: {self.name}, and age: {self.age}")
    def feed(self): 
        print(f"The animal is eating")
    def play(self): 
        print(f"animal is playing")

class Dog(Animal): 
    def __init__(self, name, age):
        super().__init__(name, age)

    def __str__(self):
        return f"{super().__str__()}"

    def sound(self): 
        print("woof!")
    def feed(self): 
        print("the dog is eating happily")
    def play(self):
        print(f"dog is playing with bone toy")
```



# Source - https://stackoverflow.com/a/41276151
# Posted by Right leg, modified by community. See post 'Timeline' for change history
# Retrieved 2026-11-30, License - CC BY-SA 3.0

import folder.file as myModule
k = myModule.Klasa()


# Source - https://stackoverflow.com/a/41276151
# Posted by Right leg, modified by community. See post 'Timeline' for change history
# Retrieved 2026-11-30, License - CC BY-SA 3.0

from folder import file
k = file.Klasa()


Ai wants me to add the moduole thingy / fix it through this: 

``` py 
import sys
from pathlib import Path

# Add the parent directory to Python's search path
sys.path.append(str(Path(__file__).resolve().parent.parent))

from CHONK.ChonkPPT4IT import Chonk

# immutable
class Brick(Chonk):
    def __init__(self, self_capacity=4):
        super().__init__(self_capacity)
```

comments to the thing: 

``` py 
import sys
from pathlib import Path

# Temporarily add the parent folder to Python's search path
# so this script can find and import from the sibling 'CHONK' folder.
sys.path.append(str(Path(__file__).resolve().parent.parent))

from CHONK.ChonkPPT4IT import Chonk

# Allow Python to see the sibling 'CHONK' folder one level up
sys.path.append(str(Path(__file__).resolve().parent.parent))

```