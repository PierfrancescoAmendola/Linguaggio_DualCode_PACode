# 📁 DualCode v1.0 — Struttura Progetto

## 📋 Indice Completo

### 🎯 Inizio Rapido
- **[QUICKSTART.md](QUICKSTART.md)** ← **LEGGI PRIMA!**
  - Come iniziare in 30 secondi
  - Concetti chiave
  - Esempi base
  - Troubleshooting

### 📖 Documentazione
- **[README.md](README.md)** — Informazioni generali sul progetto
- **[docs/LANGUAGE_SPEC.md](docs/LANGUAGE_SPEC.md)** — Specifica ufficiale del linguaggio
- **[docs/GRAMMAR.md](docs/GRAMMAR.md)** — Grammatica formale EBNF
- **[docs/FORMAL_SEMANTICS.md](docs/FORMAL_SEMANTICS.md)** — Semantica operazionale matematica

### 🔧 Codice Sorgente
```
src/
├── main.py              ← Entry point (interprete)
├── lexer.py             ← Tokenizzazione
├── parser.py            ← Parsing AST
├── ast_nodes.py         ← Nodi AST con Visitor pattern
├── tokens.py            ← Definizioni token
├── types.py             ← Sistema di tipi
├── type_checker.py      ← Type checking statico
├── symbol_table.py      ← Symbol table e Environments
└── interpreter.py       ← Interprete con Big-Step semantics
```

### 📚 Esempi
```
examples/
├── hello.dual           ← Hello World
├── fibonacci.dual       ← Sequenza Fibonacci
├── arrays.dual          ← Operazioni su array
├── functions.dual       ← Definizione funzioni
├── mixed_language.dual  ← Codice misto IT/EN
├── sorting.dual         ← Bubble Sort
└── complete.dual        ← Esempio completo con tutte le feature
```

## 🏗️ Architettura Pipeline

```
Codice Sorgente (.dual)
        ↓
    [LEXER]
        ↓
   Token Stream
        ↓
    [PARSER]
        ↓
   AST (Abstract Syntax Tree)
        ↓
 [TYPE CHECKER] ← Valutazione: Γ ⊢ e : τ
        ↓
[INTERPRETER] ← Esecuzione: ⟨s, σ⟩ ⇓ σ'
        ↓
     Output
```

## 📦 File Breakdown

### `src/main.py` — Entry Point
- REPL interattivo
- Esecuzione di file `.dual`
- Gestione errori
- Debug modes (TOKENS, AST)

**Uso:**
```bash
python3 src/main.py                    # REPL
python3 src/main.py file.dual          # Esegui file
python3 src/main.py --help             # Help
```

### `src/lexer.py` — Tokenizzazione
- Normalizzazione IT/EN
- Gestione commenti
- Stringhe e numeri
- Error reporting

**Pipeline: Source → Tokens**

### `src/parser.py` — Parsing
- Parser ricorsivo discendente LL(1)
- Costruzione AST
- Precedenza operatori
- Error recovery

**Pipeline: Tokens → AST**

### `src/ast_nodes.py` — Nodi AST
- Gerarchia di nodi (Statement, Expression)
- Pattern Visitor per traversal
- Type information (type_info)

**Visitor Pattern Implementation:**
```python
class ASTNode:
    def accept(self, visitor):
        # dispatch al visitor appropriato
```

### `src/type_checker.py` — Type Checking
- Giudizi di tipo (Γ ⊢ e : τ)
- Type inference semplice
- Error reporting

**Pipeline: AST → Type-checked AST**

### `src/types.py` — Sistema di Tipi
- Enum Type (INT, FLOAT, STRING, BOOLEAN, ARRAY)
- TypeInfo (tipo + element_type per array)
- Type compatibility checking

### `src/interpreter.py` — Interprete
- Big-Step semantics (⟨e, σ⟩ ⇓ v)
- Environment stack
- Call stack
- Runtime values

## 🔄 Flusso di Esecuzione Esempio

File: `hello.dual`
```dualcode
declare string name = "World"
show "Hello, " + name + "!"
```

### 1️⃣ LEXER
```
Token(DECLARE, "declare")
Token(STRING_TYPE, "string")
Token(IDENTIFIER, "name")
Token(ASSIGN, "=")
Token(STRING, "World")
...
Token(EOF)
```

### 2️⃣ PARSER
```
Program([
  VariableDeclaration(
    name="name",
    var_type=STRING,
    initializer=Literal("World", STRING)
  ),
  PrintStatement(
    BinaryExpression(
      Literal("Hello, ", STRING),
      ADD,
      VariableReference("name")
    )
  )
])
```

### 3️⃣ TYPE CHECKER
```
✓ Type check passa
- name : STRING dichiarata
- "Hello, " + name è compatibile (STRING + STRING → STRING)
- show accetta quallenque tipo ✓
```

### 4️⃣ INTERPRETER
```
Execute VariableDeclaration:
  σ["name"] = "World"

Execute PrintStatement:
  Valuta BinaryExpression:
    left: "Hello, "
    right: σ["name"] = "World"
    op: ADD (string concat)
    → "Hello, World!"
  Output: "Hello, World!"
```

## 🎓 Dominio Formale

### Valori
```
v ∈ Val ::= ℤ | ℝ | String | Boolean | Array | null
```

### Tipi
```
τ ∈ Type ::= Int | Float | String | Boolean | Array<τ> | Void
```

### Ambiente di Tipi
```
Γ : Identifier ⇀ Type
```

### Store (Memoria Runtime)
```
σ : Identifier ⇀ Val
```

### Giudizi
```
Typing:      Γ ⊢ e : τ
Evaluation:  ⟨e, σ⟩ ⇓ v (expressions)
Execution:   ⟨s, σ⟩ ⇓ σ' (statements)
```

## 🧪 Testing Manuale

### Test Type Checking
```bash
# Questo produrrà TypeError
echo 'declare int x = "hello"' > test.dual
python3 src/main.py test.dual
```

Output:
```
❌ TypeError at line 1, column 16: Cannot assign STRING to INT variable 'x'
```

### Test Interpreter
```bash
python3 src/main.py examples/fibonacci.dual
```

### Test REPL
```bash
python3 src/main.py
>>> declare int x = 10
>>> show x * 2
20
>>> exit
```

## 📊 Statistiche Progetto

- **Python files**: 8 (lexer, parser, AST, types, type_checker, symbol_table, interpreter, main)
- **Documentation**: 4 (LANGUAGE_SPEC, GRAMMAR, FORMAL_SEMANTICS, QUICKSTART)
- **Examples**: 7 (hello, fibonacci, arrays, functions, mixed_language, sorting, complete)
- **Lines of Code**: ~2800 (excluding docs)
- **Type System**: Statico, non-nullable
- **Semantica**: Big-Step operazionale

## 🚀 Roadmap

### ✅ v1.0 (CURRENT)
- [x] Lexer bilingue
- [x] Parser LL(1)
- [x] AST completo
- [x] Type checker statico
- [x] Interpreter
- [x] Semantica formale

### 🔄 v1.1 (Next)
- [ ] CLI ufficiale `dual` command
- [ ] Better error messages
- [ ] Function type annotations

### 🎯 v2.0 (Long-term)
- [ ] Bytecode compiler
- [ ] VM DualCode
- [ ] Standard library
- [ ] Module system

## 💡 Spunti di Estensione

### Per Studenti
1. **Aggiungere tipi**: Struct, Union, Generic
2. **Aggiungere features**: Pattern matching, Destructuring
3. **Aggiungere analisi**: Liveness, Dead code elimination
4. **Compilazione**: Generare bytecode

### Per Ricercatori
1. **Formalizzazione**: Coq/Isabelle proofs
2. **Type inference**: Algorithm W
3. **Optimizations**: SSA, dataflow analysis
4. **Runtime**: JIT compilation

## 📞 Contatti & Info

**Progetto**: DualCode v1.0  
**Estensione File**: `.dual`  
**Linguaggio**: Python 3.8+  
**Pipeline**: Source → Lexer → Parser → TypeChecker → Interpreter  
**Paradigma**: Imperativo Strutturato  
**Type System**: Statico  
**Licenza**: MIT

---

**🇮🇹🇬🇧 DualCode** — Linguaggio formalmente definito per l'insegnamento
