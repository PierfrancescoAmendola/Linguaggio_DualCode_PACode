# 🚀 DualCode v1.0 — Quick Start

Benvenuto in **DualCode**, il linguaggio bilingue imperativo con type checking statico!

## ⚡ 30 Secondi per Iniziare

### 1. Installa Python 3.8+

```bash
python3 --version
```

### 2. Esegui Hello World

```bash
python3 /path/to/DualCode/src/main.py /path/to/DualCode/examples/hello.dual
```

**Output:**
```
Hello, World! 🌍
Ciao, Mondo! 🇮🇹
Benvenuto, Pierfrancesco!
```

### 3. Modalità Interattiva (REPL)

```bash
cd /path/to/DualCode
python3 src/main.py
```

```
🇮🇹🇬🇧 DualCode v1.0 - Interactive REPL
Linguaggio imperativo bilingue con type checking statico
Digita 'exit' o 'esci' per uscire
============================================================
>>> show "Ciao dal REPL!"
Ciao dal REPL!
>>> declare int x = 42
>>> show x
42
>>> exit
Arrivederci! 👋
```

## 📝 Il Tuo Primo Programma

Crea `mioprogramma.dual`:

```dualcode
// Il nostro primo programma
declare int numero = 10

if numero is greater than 5 then:
{
    show "Numero grande!"
}
else:
{
    show "Numero piccolo!"
}
```

Esegui:
```bash
python3 src/main.py mioprogramma.dual
```

## 🎯 Concetti Chiave

### Variabili (Dichiarazione Esplicita)

```dualcode
declare int x = 5           // intero
declare float pi = 3.14     // decimale
declare string name = "Anna" // stringa
declare boolean flag = true  // booleano
```

### Controllollo Flusso

```dualcode
/// If-Else
if x > 10 then:
{
    show "Grande"
}
else:
{
    show "Piccolo"
}

// While
while x < 100 do:
{
    x = x + 5
}

// For
for i from 0 to 10 step 1:
{
    show i
}
```

### Funzioni

```dualcode
function somma(a, b):
{
    return a + b
}

declare int risultato = somma(5, 3)
show risultato  // 8
```

### Array

```dualcode
declare array numeri = [1, 2, 3, 4, 5]

// Operazioni
append 6 to numeri
insert 0 at index 0 in numeri
remove element at 2 from numeri

// Accesso
declare int primo = numeri[0]
```

### Bilingue — Puoi Mescolare IT/EN!

```dualcode
dichiara intero x = 10
declare string y = "test"

se x is greater than 5 allora:
{
    mostra "Ok: " + y
}
```

## 📚 Documentazione Completa

### Per Imparare il Linguaggio
👉 [Language Specification](docs/LANGUAGE_SPEC.md)

### Grammatica Formale
👉 [Grammar (EBNF)](docs/GRAMMAR.md)

### Semantica Matematica
👉 [Formal Semantics](docs/FORMAL_SEMANTICS.md)

## 🔧 Esegui gli Esempi

```bash
# Hello World
python3 src/main.py examples/hello.dual

# Fibonacci
python3 src/main.py examples/fibonacci.dual

# Fibonacci
python3 src/main.py examples/arrays.dual

# Funzioni
python3 src/main.py examples/functions.dual

# Misto IT/EN
python3 src/main.py examples/mixed_language.dual

# Sorting
python3 src/main.py examples/sorting.dual

# Completo
python3 src/main.py examples/complete.dual
```

## 🐛 Debug

Aggiungi environment variables per debug:

```bash
# Mostra i token
DUALCODE_DEBUG_TOKENS=1 python3 src/main.py examples/hello.dual

# Mostra l'AST
DUALCODE_DEBUG_AST=1 python3 src/main.py examples/hello.dual
```

## ⚠️ Errori Comuni

### Type Error
```dualcode
declare int x = "hello"  // ❌ TypeError: Cannot assign STRING to INT
```

### Variable Undefined
```dualcode
show y  // ❌ RuntimeError: Undefined variable 'y'
```

### Array Index Out of Bounds
```dualcode
declare array a = [1, 2, 3]
show a[5]  // ❌ RuntimeError: Index 5 out of bounds
```

## ✨ Caratteristiche v1.0

✅ **Type Checking Statico** — Errori di tipo trovati prima dell'esecuzione  
✅ **Bilingue Perfetto** — Italia e inglese sono equivalenti  
✅ **Formalmente Definito** — Semantica operazionale completa  
✅ **Interpretato** — Esecuzione diretta dell'AST  
✅ **Educativo** — Perfetto per imparare algoritmi e strutture dati

## 🎓 Cosa Puoi Imparare

- ✅ Algoritmi (Fibonacci, sorting, etc.)
- ✅ Strutture dati (array, scope, environment)
- ✅ Type systems (inference, checking)
- ✅ Interpreteri e parsing
- ✅ Semantica formale dei linguaggi

## 💡 Prossimi Step

1. **Leggi la specifica** → [Language Specification](docs/LANGUAGE_SPEC.md)
2. **Prova gli esempi** → `examples/`
3. **Scrivi il tuo programma** → crea `.dual` file
4. **Leggi la semantica formale** → [Formal Semantics](docs/FORMAL_SEMANTICS.md)

## 🆘 Aiuto

```bash
python3 src/main.py --help
```

## 📧 Info

**Progetto**: DualCode v1.0  
**Estensione**: `.dual`  
**Linguaggio di Implementazione**: Python 3.8+  
**Licenza**: MIT

---

**Buona programmazione!** 🇮🇹🇬🇧
