# 🌐 DualCode - Linguaggio Bilingue per l'Insegnamento

**DualCode** è un linguaggio di programmazione didattico che supporta sintassi in **Italiano** e **Inglese**, anche mescolate nello stesso script.

## 🚀 Esecuzione Rapida

```bash
# Esegui l'interprete con gli esempi integrati
python3 dualcode_interpreter.py

# Esegui un file DualCode
python3 -c "from dualcode_interpreter import run_dualcode; run_dualcode(open('esempio.dc').read())"
```

## 📚 Sintassi del Linguaggio

### 1. Dichiarazione Variabili

```dualcode
declare int x = 10
dichiara string nome = "Marco"
inizializza int età = 25
```

**Parole chiave**: `declare`, `dichiara`, `inizializza`, `initialize`  
**Tipi supportati**: `int`, `string`

### 2. Array

```dualcode
# Dichiarazione
declare array lista = [1, 2, 3, 4, 5]
dichiara array nomi = ["Anna", "Luca", "Sara"]

# Aggiunta elementi
append 6 to lista
inserisci "Marco" in nomi
aggiungi 100 a lista
```

**Parole chiave**: `append`, `inserisci`, `aggiungi` + `to`, `in`, `a`

### 3. Output

```dualcode
show "Ciao Mondo!"
mostra x
stampa lista
print "Hello World!"
```

**Parole chiave**: `show`, `mostra`, `stampa`, `print`

### 4. Input

```dualcode
declare int numero = 0
leggi numero

dichiara string nome = ""
read nome
```

**Parole chiave**: `read`, `leggi`, `ascolta`

### 5. Condizioni (If/Else)

```dualcode
se x > 10 allora: {
    mostra "Grande!"
}
altrimenti: {
    stampa "Piccolo"
}

if età is greater than 18 then: {
    print "Adulto"
}
else {
    show "Minorenne"
}
```

**Parole chiave**: 
- Condizione: `if`, `se`
- Then: `then`, `allora`
- Else: `else`, `altrimenti`, `otherwise`

### 6. Operatori di Confronto

**Simbolici**:
```dualcode
x > 5    # maggiore
x < 10   # minore
x == 5   # uguale (non supportato, usa operatori naturali)
```

**Naturali**:
```dualcode
x è maggiore di 5
x è minore di 10
x è uguale a 5
x is greater than 5
x is less than 10
x equals 5
```

### 7. Operatori Matematici

```dualcode
dichiara int a = 10
dichiara int b = 3

mostra a + b    # 13
mostra a - b    # 7
mostra a * b    # 30
mostra a / b    # 3 (divisione intera)
```

### 8. Cicli

**Ripeti N volte**:
```dualcode
ripeti 5 volte {
    stampa "Ciao!"
}

repeat 3 times {
    print "Hello!"
}
```

**Ripeti fino a condizione**:
```dualcode
declare int i = 0
ripeti fino a quando i è uguale a 5 {
    mostra i
    i = i + 1
}

initialize int counter = 0
repeat until counter > 10 {
    print counter
    counter = counter + 1
}
```

**Parole chiave**: `ripeti`, `repeat`, `volte`, `times`, `fino`, `until`, `quando`, `while`

### 9. Operatore Ternario

```dualcode
dichiara int età = 20
dichiara string status = (età > 18) ? "Adulto" : "Minorenne"
mostra status
```

## ✨ Caratteristiche Avanzate

### Mix Italiano/Inglese
```dualcode
initialize int numero = 42
se numero > 40 then: {
    print "Fantastico!"
}
append 100 to lista
```

### Commenti
```dualcode
# Questo è un commento
declare int x = 5  # commento inline
```

### Strongly Typed
```dualcode
declare int x = 10
x = "testo"  # ❌ ERRORE: x è di tipo INT!
```

### Case Insensitive
```dualcode
DECLARE int x = 5
Show x
STAMPA "OK"
```

## 🎓 Esempi Didattici

### Esempio 1: Calcolo Media
```dualcode
dichiara array voti = [7, 8, 9, 6, 10]
dichiara int somma = 0
dichiara int conta = 5

ripeti 5 volte {
    # Nei futuri update aggiungeremo accesso array[i]
    somma = somma + 8  # placeholder
}

mostra "Media: "
mostra somma / conta
```

### Esempio 2: Quiz
```dualcode
dichiara int risposta = 0
mostra "Quanto fa 7 x 8?"
leggi risposta

se risposta è uguale a 56 allora: {
    stampa "Corretto! ✓"
}
altrimenti: {
    mostra "Sbagliato! La risposta è 56"
}
```

### Esempio 3: Conta alla rovescia
```dualcode
declare int countdown = 5
ripeti fino a quando countdown è minore di 0 {
    print countdown
    countdown = countdown - 1
}
mostra "Partenza! 🚀"
```

## 🔧 Uso Avanzato dell'Interprete

### Modalità Debug
```python
from dualcode_interpreter import run_dualcode

code = """
declare int x = 10
mostra x
"""

# Esegui con debug attivo
run_dualcode(code, debug=True)
```

Output:
```
=== FASE 1: LEXING ===
Token(DECLARE, declare)
Token(INT, int)
...

=== FASE 2: PARSING ===
AST costruito con 2 statement

=== FASE 3: ESECUZIONE ===
10

=== VARIABILI FINALI ===
x = 10
```

### Integrazione in Python
```python
from dualcode_interpreter import Lexer, Parser, Interpreter

# Compila ed esegui
code = 'dichiara int x = 42\nmostra x'
lexer = Lexer(code)
tokens = lexer.tokenize()
parser = Parser(tokens)
ast = parser.parse()
interpreter = Interpreter()
interpreter.run(ast)

# Accedi alle variabili
print(interpreter.variables['x'])  # 42
print(interpreter.output)  # ['42']
```

## 📋 Messaggi di Errore Didattici

DualCode fornisce messaggi chiari per aiutare l'apprendimento:

```dualcode
mostra x
```
❌ `Errore di Esecuzione: Variabile 'x' non dichiarata. Hai dimenticato di dichiararla prima di usarla?`

```dualcode
declare int x = 10
x = "testo"
```
❌ `Errore di Esecuzione: La variabile 'x' è di tipo INT, non puoi assegnarle un str`

```dualcode
declare int y = 10
y = y / 0
```
❌ `Errore di Esecuzione: Divisione per zero!`

## 🛣️ Roadmap Futuri Sviluppi

- [ ] Accesso agli elementi array: `lista[0]`
- [ ] Funzioni definite dall'utente
- [ ] For-each per array
- [ ] Boolean type esplicito
- [ ] Operatori logici (and, or, not)
- [ ] Modulo/resto (%)
- [ ] Import/export moduli
- [ ] REPL interattivo

## 📄 Licenza

Progetto didattico open source - Usa liberamente per l'insegnamento!

## 👨‍💻 Autore

Interprete creato per facilitare l'apprendimento della programmazione attraverso un linguaggio naturale e intuitivo.

---

**Buon coding! 🚀**
