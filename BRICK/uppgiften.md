# List övning 2: Skapa en Tuple som ärver av List 
I Python är en tuple oföränderlig (immutable) – när den väl är skapad går det inte att lägga till, ta bort eller ändra dess element. I denna övning ska du bygga klassen Tuple genom att ärva från List. 

### Regler och Arv 
* Tuple ska ärva från List (class Tuple(List):). 
* Samma regler för self._data gäller som i List: ingen len() på self._data, ingen slicing, inga inbyggda listmetoder och ingen + på listor. 
* Du får använda super() för att återanvända logik från List där det är lämpligt. 

## 1. Konstruktor 
__init__(self, items=None) 
* Ska anropa basklassens konstruktor (super().__init__(...)). 
* Om items skickas in (till exempel en vanlig lista eller tupel med element) ska dessa fyllas på i arrayen. Använd en loop och super().append(item) för att lägga in elementen vid initiering. 
* Om items är None skapas en tom tupel. 

## 2. Läsa och inspektera 
* get(self, index), size(self), is_empty(self) och __contains__(self, value) ska fungera precis som i List. 
* __str__(self): Returnera en sträng på formatet "(1, 2, 3)". 
* Specialfall: Om tupeln har exakt ett element (t.ex. 5), ska den skrivas ut med kommatecken på Python-vis: "(5,)". En tom tupel skrivs som "()". 
* count(self, value): Returnerar hur många gånger value förekommer i tupeln.  
* index_of(self, value): Returnerar indexet för första förekomsten av value.  

## 3. Blockera förändringar (Immutability) 
Eftersom en tuple inte får ändras efter att den skapats ska metoder som ändrar innehållet blockeras: 
* set(self, index, value), append(self, value), insert(self, index, value), pop(self, index=-1), remove(self, value) och clear(self)  