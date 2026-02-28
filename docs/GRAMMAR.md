# Grammatica Formale DualCode (EBNF)

## Notazione

- `|` = alternativa (OR)
- `[ ]` = opzionale (0 o 1)
- `{ }` = ripetizione (0 o più)
- `( )` = raggruppamento
- `;` = fine regola
- `" "` = letterali

## Grammatica Completa

### Program

```ebnf
program = { statement } ;
```

### Statements

```ebnf
statement = variable_declaration
          | array_declaration
          | assignment
          | if_statement
          | while_statement
          | for_statement
          | function_declaration
          | return_statement
          | print_statement
          | input_statement
          | array_operation
          | increment_decrement
          | expression_statement
          ;
```

### Declarations

```ebnf
variable_declaration = ("declare" | "dichiara" | "initialize" | "inizializza")
                       type identifier [ "=" expression ] ;

array_declaration = ("declare" | "dichiara")
                    "array"
                    identifier
                    [ "=" "[" expression_list "]" ] ;

expression_list = expression { "," expression } ;

type = "int" | "intero"
     | "float" | "decimale"
     | "string" | "stringa"
     | "boolean" | "booleano"
     ;

assignment = identifier "=" expression ;
```

### Control Flow

```ebnf
if_statement = ("if" | "se")
               expression
               ("then" | "allora")
               ":"
               block
               [ ("else" | "altrimenti") ":" block ]
               ;

while_statement = ("while" | "mentre")
                  expression
                  ("do" | "fai")
                  ":"
                  block
                  ;

for_statement = ("for" | "per")
                identifier
                ("from" | "da")
                expression
                ("to" | "a")
                expression
                [ ("step" | "passo") expression ]
                ":"
                block
                ;

block = "{" { statement } "}" ;
```

### Functions

```ebnf
function_declaration = ("function" | "funzione")
                       identifier
                       "(" [ parameter_list ] ")"
                       ":"
                       block
                       ;

parameter_list = identifier { "," identifier } ;

return_statement = ("return" | "ritorna") [ expression ] ;
```

### I/O

```ebnf
print_statement = ("show" | "mostra") expression ;

input_statement = ("read" | "leggi") identifier ;
```

### Array Operations

```ebnf
array_operation = append_operation
                | insert_operation
                | remove_operation
                ;

append_operation = ("append" | "aggiungi")
                   expression
                   ("to" | "a")
                   identifier
                   ;

insert_operation = ("insert" | "inserisci")
                   expression
                   ("at" | "alla")
                   ("index" | "posizione")
                   expression
                   ("in")
                   identifier
                   ;

remove_operation = ("remove" | "rimuovi")
                   ("element" | "elemento")
                   ("at")
                   expression
                   ("from" | "da")
                   identifier
                   ;
```

### Increment/Decrement

```ebnf
increment_decrement = ("increment" | "incrementa" | "decrement" | "decrementa")
                      identifier
                      ("by" | "di")
                      expression
                      ;
```

### Expression Statement

```ebnf
expression_statement = expression ;
```

### Expressions (Precedence Climbing)

```ebnf
expression = logical_or ;

logical_or = logical_and { ("or" | "oppure") logical_and } ;

logical_and = equality { ("and" | "e") equality } ;

equality = comparison { ( "==" | "!=" ) comparison } ;

comparison = term { comparison_operator term } ;

comparison_operator = ">"
                    | "<"
                    | ">="
                    | "<="
                    | ("is" ("greater" | "less") "than")
                    | ("è" ("maggiore" | "minore") "di")
                    ;

term = factor { ( "+" | "-" ) factor } ;

factor = unary { ( "*" | "/" ) unary } ;

unary = ( "!" | "not" | "non" | "-" ) unary
      | primary
      ;

primary = integer
        | float
        | string
        | boolean
        | identifier
        | function_call
        | array_access
        | "(" expression ")"
        ;
```

### Terminals

```ebnf
identifier = letter { letter | digit | "_" } ;

integer = digit { digit } ;

float = digit { digit } "." digit { digit } ;

string = '"' { character } '"' ;

boolean = "true" | "vero" | "false" | "falso" ;

letter = "a" | "b" | ... | "z" | "A" | "B" | ... | "Z" ;

digit = "0" | "1" | "2" | ... | "9" ;

character = any_unicode_character_except_quote_or_newline ;
```

### Function Call e Array Access

```ebnf
function_call = identifier "(" [ argument_list ] ")" ;

argument_list = expression { "," expression } ;

array_access = identifier "[" expression "]" ;
```

### Comments

```ebnf
line_comment = "//" { any_character_except_newline } ;

block_comment = "/*" { any_character } "*/" ;
```

## Proprietà della Grammatica

### LL(1) Compatibility

La grammatica è progettata per essere parsabile con un parser ricorsivo discendente a discesa LL(1):

- **No Left Recursion**: Tutte le ricorsioni sono right-recursive
- **No Ambiguity**: Ogni produzione è disambiguabile con 1 token di lookahead
- **Clear FIRST sets**: Ogni alternativa ha FIRST set distinto

### Risoluzione Ambiguità

#### 1. Keyword Bilingue

Il lexer normalizza le keyword IT/EN **prima** del parsing:

```
dichiara → DECLARE token
declare  → DECLARE token
```

Il parser vede solo token normalizzati, quindi non c'è ambiguità.

#### 2. If-Else (Dangling Else)

Risolto con `:` obbligatorio e blocchi `{ }`:

```dualcode
if cond then: { } else: { }
```

Non esiste ambiguità perché il blocco else è esplicitamente delimitato.

#### 3. Assignment vs Expression Statement

Lookahead di 1 token:

```
identifier "=" → assignment
identifier "(" → function call (expression statement)
identifier altro → error
```

#### 4. Verbal Comparisons

```
"is" "greater" "than" → GREATER comparison operator
```

Richiede 3 token ma è disambiguato dal parser ricorsivo.

### Blocchi Obbligatori

Diversamente da Python, DualCode richiede sempre `{ }`:

```dualcode
// ✅ Corretto
if x > 5 then:
{
    show x
}

// ❌ Errato (non supportato)
if x > 5 then: show x
```

Questo elimina problematiche di indentazione e rende il parsing più semplice.

## Mapping Token

| Keyword IT | Keyword EN | Token Interno |
|------------|------------|---------------|
| dichiara | declare | DECLARE |
| inizializza | initialize | DECLARE |
| intero | int | INT |
| decimale | float | FLOAT_TYPE |
| stringa | string | STRING_TYPE |
| booleano | boolean | BOOLEAN |
| se | if | IF |
| allora | then | THEN |
| altrimenti | else | ELSE |
| mentre | while | WHILE |
| fai | do | DO |
| per | for | FOR |
| da | from | FROM |
| a | to | TO |
| passo | step | STEP |
| funzione | function | FUNCTION |
| ritorna | return | RETURN |
| mostra | show | SHOW |
| leggi | read | READ |
| aggiungi | append | APPEND |
| inserisci | insert | INSERT |
| rimuovi | remove | REMOVE |
| alla | at | AT |
| posizione | index | INDEX |
| elemento | element | ELEMENT |
| e | and | AND |
| oppure | or | OR |
| non | not | NOT |
| vero | true | TRUE |
| falso | false | FALSE |
| è | is | IS |
| maggiore | greater | GREATER |
| minore | less | LESS |
| di | than | THAN |
| incrementa | increment | INCREMENT |
| decrementa | decrement | DECREMENT |

## Whitespace e Newlines

- Whitespace (spazi, tab) è **ignorato**
- Newlines sono **ignorati** (non significativi)
- Il linguaggio è **free-form**

```dualcode
// Tutti equivalenti:

declare int x = 5

declare
    int
    x
    =
    5

declare int x=5
```

## Case Sensitivity

DualCode è **case-insensitive** per le keyword:

```dualcode
// Tutti equivalenti (normalizzati dal lexer):
declare
Declare
DECLARE
DeCLaRe
```

Gli identificatori sono **case-sensitive**:

```dualcode
declare int myVar = 5
declare int MyVar = 10  // Variabile diversa
```

---

**Nota**: Questa grammatica è implementata in [parser.py](../src/parser.py) usando un parser ricorsivo discendente.
