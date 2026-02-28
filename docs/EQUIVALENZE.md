# 📋 Equivalenze Linguistiche DualCode

DualCode permette di scrivere lo stesso codice in **infinite combinazioni** di italiano e inglese. Questa guida mostra tutte le alternative disponibili.

---

## 🖨️ Stampa (Show/Print/Mostra/Stampa)

### Sintassi Alternative:
```dualcode
// TRADIZIONALE INGLESE
show "Ciao"

// TRADIZIONALE ITALIANO
mostra "Ciao"

// ALTERNATIVA INGLESE
print "Ciao"

// ALTERNATIVA ITALIANA
stampa "Ciao"
```

### Esempi Misti:
```dualcode
show "Stampiamo"
mostra "alcuni"
print "messaggi"
stampa "insieme!"
```

### Con Variabili:
```dualcode
declare int age = 25

// Tutti equivalenti:
show "Età: " + age
mostra "Età: " + age
print "Età: " + age
stampa "Età: " + age
```

---

## 📦 Dichiarazioni (Declare/Dichiara/Initialize/Inizializza)

### Sintassi Alternative:
```dualcode
// DECLARE (inglese)
declare int x = 10

// DICHIARA (italiano)
dichiara intero x = 10

// INITIALIZE (inglese)
initialize string name = "Mario"

// INIZIALIZZA (italiano)
inizializza stringa name = "Mario"
```

### Tutti Equivalenti:
```dualcode
declare int a = 5
dichiara intero a = 5
initialize int a = 5
inizializza intero a = 5

// Anche con float/decimale
declare float price = 19.99
dichiara decimale price = 19.99

// Con string/stringa
declare string city = "Roma"
dichiara stringa city = "Roma"

// Con boolean/booleano
declare boolean active = true
dichiara booleano active = true
```

### Misto Italiano-Inglese:
```dualcode
declare int x = 10
dichiara stringa name = "John"
initialize float height = 1.75
inizializza booleano valid = true
```

---

## 🔢 Tipi di Dati

### Integer:
```dualcode
declare int number = 42        // Inglese
dichiara intero number = 42    // Italiano
```

### Float:
```dualcode
declare float price = 9.99     // Inglese
dichiara decimale price = 9.99 // Italiano
```

### String:
```dualcode
declare string name = "Mario"     // Inglese
dichiara stringa name = "Mario"   // Italiano
```

### Boolean:
```dualcode
declare boolean active = true      // Inglese
dichiara booleano active = true    // Italiano

// Valori:
declare boolean x = true      // true (inglese)
dichiara booleano x = vero    // vero (italiano)
declare boolean y = false     // false (inglese)
dichiara booleano y = falso   // falso (italiano)
```

---

## ❓ Condizionali (If/Se)

### Sintassi Base Alternative:
```dualcode
// INGLESE
if age > 18 then:
{
    show "Adulto"
}

// ITALIANO
se age > 18 allora:
{
    mostra "Adulto"
}
```

### With Else:
```dualcode
// INGLESE
if age > 18 then:
{
    show "Adulto"
}
else:
{
    show "Minorenne"
}

// ITALIANO
se age > 18 allora:
{
    mostra "Adulto"
}
altrimenti:
{
    mostra "Minorenne"
}
```

### Misto:
```dualcode
if age is greater than 18 then:
{
    mostra "Sei adulto"
}
else:
{
    show "Non sei ancora adulto"
}
```

---

## Loop: While (While/Mentre)

### Sintassi Alternative:
```dualcode
// INGLESE
while i < 10 do:
{
    show i
    increment i by 1
}

// ITALIANO
mentre i < 10 fai:
{
    mostra i
    increment i by 1
}
```

### Misto:
```dualcode
declare int counter = 0
while counter < 5 do:
{
    mostra counter
    increment counter by 1
}
```

---

## Loop: For (For/Per)

### Sintassi Alternative:
```dualcode
// INGLESE
for i from 0 to 10 step 1:
{
    show i
}

// ITALIANO
per i da 0 a 10 passo 1:
{
    mostra i
}
```

### Equivalenze Dettagliate:
```dualcode
// INGLESE COMPLETO
for i from 0 to 10 step 2:
{
    show i
}

// ITALIANO COMPLETO
per i da 0 a 10 passo 2:
{
    mostra i
}

// MISTO
for i da 0 to 10 passo 1:
{
    show i
}
```

---

## 🔀 Operatori Logici

### AND:
```dualcode
// INGLESE
if x > 5 and y > 10 then:
{
    show "Entrambi veri"
}

// ITALIANO
se x > 5 e y > 10 allora:
{
    mostra "Entrambi veri"
}

// MISTO
if x > 5 e y > 10 then:
{
    mostra "Entrambi veri"
}
```

### OR:
```dualcode
// INGLESE
if day == 6 or day == 7 then:
{
    show "Weekend"
}

// ITALIANO
se day == 6 oppure day == 7 allora:
{
    mostra "Weekend"
}
```

### NOT:
```dualcode
// INGLESE
if ! isRaining then:
{
    show "Usciamo"
}

// ITALIANO
se non isRaining allora:
{
    mostra "Usciamo"
}
```

---

## 📊 Operatori di Confronto

### Versioni Alternative:
```dualcode
// SIMBOLI (tutti i linguaggi)
x > 5       // Maggiore
x < 5       // Minore
x >= 5      // Maggiore o uguale
x <= 5      // Minore o uguale
x == 5      // Uguale
x != 5      // Diverso

// PAROLE (INGLESE)
if x is greater than 5 then: { }
if x is less than 5 then: { }

// PAROLE (ITALIANO)
se x è maggiore di 5 allora: { }
se x è minore di 5 allora: { }
```

---

## 🎯 Funzioni (Function/Funzione)

### Sintassi Alternative:
```dualcode
// INGLESE
function add(a, b):
{
    return a + b
}

// ITALIANO
funzione add(a, b):
{
    return a + b
}

// CHIAMATA (uguale)
declare int result = add(5, 3)
```

### Con Corpo Misto:
```dualcode
function greet(name):
{
    show "Ciao " + name
    mostra "Benvenuto!"
}

greet("Mario")
```

---

## 📚 Array

### Dichiarazione:
```dualcode
// INGLESE
declare array items = [1, 2, 3]

// ITALIANO
dichiara array items = [1, 2, 3]
```

### Operazioni:
```dualcode
declare array numbers = [1, 2, 3]

// APPEND (INGLESE)
append 4 to numbers

// AGGIUNGI (ITALIANO - alternativa)
aggiungi 4 a numbers

// INSERT (INGLESE)
insert 10 at index 0 in numbers

// INSERISCI (ITALIANO)
inserisci 10 alla posizione 0 in numbers

// REMOVE (INGLESE)
remove element at 0 from numbers

// RIMUOVI (ITALIANO)
rimuovi elemento alla posizione 0 da numbers
```

---

## 🎨 Programma Completamente Misto

```dualcode
// Mix perfetto di italiano e inglese

declare int age = 25
dichiara stringa name = "Mario"

if age > 18 e name == "Mario" allora:
{
    show "Benvenuto " + name
    mostra "Hai " + age + " anni"
}

per i da 0 a 4 passo 1:
{
    declare array colours = ["rosso", "blu", "verde"]
    show colours[i]
}

function greet(person):
{
    mostra "Ciao " + person
    show "Welcome!"
}

greet(name)
```

---

## � Somma di Array (Sum/Somma)

### Sintassi Alternative:
```dualcode
// INGLESE - Somma tutti gli elementi
sum elements of numbers

// ITALIANO - Somma tutti gli elementi
somma elementi di numeri

// INGLESE - Somma un elemento specifico
sum element 2 of scores

// ITALIANO - Somma un elemento specifico
somma elemento 2 di voti
```

### Utilizzi:

**1. Somma tutti gli elementi:**
```dualcode
declare array prices = [9.99, 15.50, 24.99]
declare float total = sum elements of prices
show "Total: " + total  // Risultato: 50.48

declare array numbers = [10, 20, 30, 40, 50]
mostra somma elementi di numbers  // Stampa: 150
```

**2. Somma elemento singolo (estrae un valore):**
```dualcode
declare array data = [100, 85, 90]
declare float result = sum element 1 of data
show result  // Stampa: 85 (elemento all'indice 1)
```

**3. Mostra somma direttamente:**
```dualcode
declare array values = [5, 10, 15]
show "Total: " + sum elements of values  // Stampa: Total: 30
```

**4. Somma in espressioni:**
```dualcode
declare array arr = [2, 4, 6, 8]
declare float doubled = sum elements of arr * 2
show doubled  // Stampa: 40 (somma = 20, doppio = 40)

// In italiano:
declare array arr = [1, 2, 3]
declare float triple = somma elementi di arr * 3
mostra triple  // Stampa: 18 (somma = 6, triplo = 18)
```

### Tipi Supportati:
- ✅ Somma di **numeri interi (int)** → restituisce float
- ✅ Somma di **numeri decimali (float)** → restituisce float
- ❌ Somma di **stringhe** → errore (non supportato)
- ❌ Somma di **booleani** → errore (non supportato)

---

## 📋 Tabella Riassuntiva

| Funzione | Inglese | Italiano | Alternativa EN | Alternativa IT |
|----------|---------|----------|----------------|----------------|
| **Stampa** | `show` | `mostra` | `print` | `stampa` |
| **Dichiara** | `declare` | `dichiara` | `initialize` | `inizializza` |
| **If** | `if` | `se` | - | - |
| **Then** | `then` | `allora` | - | - |
| **Else** | `else` | `altrimenti` | - | - |
| **While** | `while` | `mentre` | - | - |
| **Do** | `do` | `fai` | - | - |
| **For** | `for` | `per` | - | - |
| **From** | `from` | `da` | - | - |
| **To** | `to` | `a` | - | - |
| **Step** | `step` | `passo` | - | - |
| **And** | `and` | `e` | - | - |
| **Or** | `or` | `oppure` | - | - |
| **Not** | `not` | `non` | `!` | `!` |
| **Function** | `function` | `funzione` | - | - |
| **Return** | `return` | `return` | - | - |
| **Int** | `int` | `intero` | - | - |
| **Float** | `float` | `decimale` | - | - |
| **String** | `string` | `stringa` | - | - |
| **Boolean** | `boolean` | `booleano` | - | - |
| **True** | `true` | `vero` | - | - |
| **False** | `false` | `falso` | - | - |
| **Sum** | `sum` | `somma` | - | - |
| **Elements** | `elements` | `elementi` | - | - |
| **Element** | `element` | `elemento` | - | - |
| **Of** | `of` | `di` | - | - |

---

## ✅ Regole Importanti

1. **Puoi mescolare liberamente**: Nulla ti obbliga a usare solo italiano o solo inglese
2. **I simboli sono universali**: `+`, `-`, `*`, `/`, `>`, `<`, `==`, `!=` funzionano sempre
3. **Alternanze legali**: Puoi usare `show` in una riga e `mostra` nella successiva
4. **Nessuna penalità**: Il linguaggio non preferisce una lingua all'altra
5. **Leggibilità**: Scegli la combinazione che rende il tuo codice più leggibile

---

**La bellezza di DualCode è proprio questa: scrivi come preferisci! 🎉**
