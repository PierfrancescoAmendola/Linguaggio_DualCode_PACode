# DualCode Language Specification

## 📘 Specifica Completa del Linguaggio

### 1. Filosofia del Linguaggio

DualCode è progettato con questi principi fondamentali:

1. **Esplicitezza**: Ogni operazione deve essere chiara (`declare int x = 5` invece di `x = 5`)
2. **Bilingua Perfetto**: IT e EN sono cittadini di prima classe, perfettamente equivalenti
3. **Educativo**: Sintassi leggibile come linguaggio naturale
4. **Non Ambiguo**: Grammatica formale rigorosa

### 2. Sistema di Tipi

#### Tipi Primitivi

| Tipo | Keywords | Descrizione | Esempi |
|------|----------|-------------|---------|
| **Integer** | `int`, `intero` | Numeri interi | `42`, `-17`, `0` |
| **Float** | `float`, `decimale` | Numeri decimali | `3.14`, `-2.5`, `0.0` |
| **String** | `string`, `stringa` | Testo | `"Hello"`, `"Ciao"` |
| **Boolean** | `boolean`, `booleano` | Vero/Falso | `true`/`vero`, `false`/`falso` |
| **Array** | `array` | Lista di elementi | `[1, 2, 3]` |

#### Type Inference Limitata

DualCode richiede dichiarazioni esplicite di tipo:

```dualcode
// ✅ Corretto
declare int x = 5

// ❌ Errato (non supportato in v0.1)
x = 5
```

#### Conversioni Implicite

- `int` → `float` (automatica quando necessario)
- Nessun'altra conversione implicita

### 3. Dichiarazione Variabili

```ebnf
variable_declaration = ("declare" | "dichiara" | "initialize" | "inizializza")
                       type identifier [ "=" expression ] ;
```

**Esempi:**

```dualcode
declare int x = 10
dichiara intero y = 20
initialize string name = "Pier"
inizializza stringa cognome = "Rossi"

// Dichiarazione senza inizializzazione
declare float temperature
```

### 4. Array

#### Dichiarazione

```dualcode
declare array numbers = [1, 2, 3, 4, 5]
dichiara array nomi = ["Mario", "Luigi", "Peach"]
```

#### Operazioni

| Operazione | IT | EN | Descrizione |
|------------|----|----|-------------|
| **Append** | `aggiungi <val> a <arr>` | `append <val> to <arr>` | Aggiunge in coda |
| **Insert** | `inserisci <val> alla posizione <idx> in <arr>` | `insert <val> at index <idx> in <arr>` | Inserisce a indice |
| **Remove** | `rimuovi elemento alla posizione <idx> da <arr>` | `remove element at <idx> from <arr>` | Rimuove elemento |
| **Access** | `<arr>[<idx>]` | `<arr>[<idx>]` | Accede a elemento |

**Esempi:**

```dualcode
append 6 to numbers
insert 0 at index 0 in numbers
remove element at 2 from numbers

declare int first = numbers[0]
```

### 5. Operatori

#### Aritmetici

| Simbolo | Operazione | Esempio |
|---------|------------|---------|
| `+` | Addizione | `5 + 3` → `8` |
| `-` | Sottrazione | `10 - 4` → `6` |
| `*` | Moltiplicazione | `3 * 4` → `12` |
| `/` | Divisione | `15 / 3` → `5` |

**Concatenazione stringhe:**

```dualcode
declare string full = "Hello" + " " + "World"
// Result: "Hello World"
```

#### Confronto

| Simbolo | Verbale (EN) | Verbale (IT) | Operazione |
|---------|--------------|--------------|------------|
| `>` | `is greater than` | `è maggiore di` | Maggiore |
| `<` | `is less than` | `è minore di` | Minore |
| `>=` | | | Maggiore o uguale |
| `<=` | | | Minore o uguale |
| `==` | | | Uguale |
| `!=` | | | Diverso |

**Esempi:**

```dualcode
if x > 5 then: { }
if x is greater than 5 then: { }
se x è maggiore di 5 allora: { }
```

#### Logici

| Simbolo | IT | EN |
|---------|----|----|
| `and` | `e` | `and` |
| `or` | `oppure` | `or` |
| `!` | `non` | `not` |

**Esempi:**

```dualcode
if x > 5 and y < 10 then: { }
se x > 5 e y < 10 allora: { }
```

### 6. Strutture di Controllo

#### If-Else

```dualcode
if <condition> then:
{
    // then block
}
else:
{
    // else block
}
```

**Esempio bilingue:**

```dualcode
se x is greater than 10 allora:
{
    mostra "Maggiore"
}
altrimenti:
{
    show "Minore o uguale"
}
```

#### While Loop

```dualcode
while <condition> do:
{
    // body
}
```

**Esempio:**

```dualcode
declare int i = 0
while i is less than 10 do:
{
    show i
    increment i by 1
}
```

#### For Loop

```dualcode
for <var> from <start> to <end> [step <step>]:
{
    // body
}
```

**Esempi:**

```dualcode
// Step 1 (default)
for i from 0 to 10:
{
    show i
}

// Step custom
per i da 0 a 100 passo 10:
{
    mostra i
}

// Step negativo
for i from 10 to 0 step -1:
{
    show i
}
```

### 7. Funzioni

#### Dichiarazione

```dualcode
function <name>(<param1>, <param2>, ...):
{
    // body
    return <value>
}
```

**Esempi:**

```dualcode
// Senza parametri
function greet():
{
    show "Hello!"
}

// Con parametri
function sum(a, b):
{
    return a + b
}

// Ricorsiva
function factorial(n):
{
    if n is less than 2 then:
    {
        return 1
    }
    else:
    {
        return n * factorial(n - 1)
    }
}
```

#### Chiamata

```dualcode
greet()
declare int result = sum(5, 10)
declare int fact = factorial(5)
```

### 8. I/O

#### Output

```dualcode
show <expression>
mostra <expression>
```

**Esempi:**

```dualcode
show "Hello World"
show 42
show x + y
mostra "Ciao " + nome
```

#### Input (Interattivo)

```dualcode
read <variable>
leggi <variable>
```

**Esempio:**

```dualcode
declare string name
show "Come ti chiami?"
read name
show "Ciao, " + name + "!"
```

### 9. Commenti

```dualcode
// Commento su singola riga

/*
   Commento
   multi-riga
*/
```

### 10. Syntactic Sugar

#### Increment/Decrement

```dualcode
increment <var> by <amount>
incrementa <var> di <amount>

decrement <var> by <amount>
decrementa <var> di <amount>
```

**Equivalenza:**

```dualcode
increment x by 5    // x = x + 5
decrement y by 3    // y = y - 3
```

### 11. Precedenza Operatori

(Dal più basso al più alto)

1. `or`, `oppure`
2. `and`, `e`
3. `==`, `!=`
4. `>`, `<`, `>=`, `<=`, `is greater than`, `is less than`
5. `+`, `-`
6. `*`, `/`
7. `-` (unario), `!`, `not`
8. `()`, `[]`, function call

### 12. Scope

- **Global Scope**: Dichiarazioni al livello top
- **Function Scope**: Parametri e variabili dentro funzioni
- **Block Scope**: Variabili dentro `{ }`

**Lookup**: Scope corrente → parent scope → global scope

**Esempio:**

```dualcode
declare int global = 100

function test():
{
    declare int local = 50
    
    if true then:
    {
        declare int block = 25
        show global  // ✓ Visibile
        show local   // ✓ Visibile
        show block   // ✓ Visibile
    }
    
    show global  // ✓ Visibile
    show local   // ✓ Visibile
    show block   // ❌ Fuori scope
}
```

### 13. Semantica di Esecuzione

1. **Lexer** tokenizza il sorgente e normalizza IT/EN
2. **Parser** costruisce l'AST
3. **Interpreter** esegue l'AST usando il pattern Visitor

### 14. Errori

#### Lexical Errors

- Caratteri non riconosciuti
- Stringhe non terminate
- Commenti multi-riga non terminati

#### Parse Errors

- Sintassi non valida
- Token inaspettati
- Blocchi non chiusi

#### Runtime Errors

- Variabile non dichiarata
- Type mismatch
- Divisione per zero
- Index out of range
- Function arity mismatch

### 15. Standard Library (v0.1)

**Nessuna** - DualCode v0.1 ha solo operatori built-in.

Previsto per v0.2:
- Math functions
- String functions
- Array utilities

### 16. Limitazioni v0.1

- ❌ Classes/OOP
- ❌ Import/Modules
- ❌ Exception handling
- ❌ Type annotations per funzioni
- ❌ Generics
- ❌ Closures avanzate
- ❌ File I/O

### 17. File Extension

**Estensione ufficiale**: `.dc`

```bash
hello.dc
fibonacci.dc
sorting.dc
```

### 18. Esempi Completi

Vedi cartella `examples/`:
- `hello.dc` - Hello World
- `fibonacci.dc` - Fibonacci
- `arrays.dc` - Array operations
- `functions.dc` - Function examples
- `mixed_language.dc` - Mixed IT/EN
- `sorting.dc` - Bubble sort
- `complete.dc` - Full feature showcase

---

## 🔮 Roadmap Futura

### v0.2
- Standard library
- Type annotations
- Try/catch
- Match/switch

### v0.3
- Classes e OOP
- Modules e import
- Interfaces
- Inheritance

### v1.0
- Bytecode compiler
- Virtual Machine
- Optimizations
- Debugger
- Language server

---

**DualCode v0.1** - Programmare nella tua lingua 🇮🇹🇬🇧
