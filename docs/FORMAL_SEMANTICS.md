# 🇮🇹🇬🇧 DualCode v1.0 - Specifica Formale

## Overview

**DualCode** è un linguaggio di programmazione imperativo, strutturato, bilingue (italiano/inglese), formalmente definito con semantica operazionale e type system statico.

### Identità Ufficiale

- **Nome**: DualCode
- **Sigla**: DC
- **Versione**: 1.0
- **Estensione**: `.dual`
- **Paradigma**: Imperativo strutturato
- **Type System**: Statico, con type checking preliminare
- **Gestione Memoria**: Stack-based con garbage collection automatico
- **Modello di Esecuzione**: Interpretato con validazione di tipo

## 1. Domini Formali

### 1.1 Valori

```
v ∈ Val ::= 
    ℤ                          (numeri interi)
  | ℝ                          (numeri decimali)
  | String                     (stringhe)
  | Boolean = {true, false}    (booleani)
  | Array(Val*)                (array eterogenei dinamici)
  | null                       (valore nullo)
```

### 1.2 Tipi

```
τ ∈ Type ::=
    Int                    (intero / intero)
  | Float                  (decimale / float)
  | String                 (stringa / string)
  | Boolean                (booleano / boolean)
  | Array<τ>               (array tipizzato)
  | Void                   (tipo vuoto, per funzioni)
```

### 1.3 Identificatori

```
x, y, z, ... ∈ Identifier
```

Vincoli:
- Inizia con lettera o `_`
- Contiene lettere, cifre, underscore
- Case-sensitive per identificatori
- Case-insensitive per keyword

### 1.4 Ambiente di Tipi

```
Γ : Identifier ⇀ Type

(ambiente finito di funzioni parziali)
```

Operazioni:
- `Γ(x)` = tipo di x in Γ
- `Γ[x ↦ τ]` = estensione di Γ mappando x a τ
- `∅` = ambiente vuoto

### 1.5 Store (Memoria Runtime)

```
σ : Identifier ⇀ Val

(memoria runtime, finita)
```

Operazioni:
- `σ(x)` = valore di x in σ
- `σ[x ↦ v]` = aggiornamento di σ
- `∅` = memoria vuota

### 1.6 Funzioni

```
Fun ∈ FunctionDef = {
    name: String,
    params: Identifier*,
    body: Statement,
    closure: Environment
}
```

## 2. Sistema di Tipi con Giudizi d'Inferenza

### 2.1 Giudizio di Tipo per Espressioni

**Giudizio**:
```
Γ ⊢ e : τ
```

**Significato**: Nell'ambiente Γ, l'espressione e ha tipo τ.

### 2.2 Regole di Tipo — Espressioni

#### Letterali

```
(T-Int)
───────────────
Γ ⊢ n : Int

dove n ∈ ℤ
```

```
(T-Float)
─────────────────
Γ ⊢ f : Float

dove f ∈ ℝ
```

```
(T-String)
──────────────────
Γ ⊢ "s" : String

dove s ∈ String
```

```
(T-Bool)
──────────────────────
Γ ⊢ true : Boolean
Γ ⊢ false : Boolean
```

#### Variabili

```
(T-Var)
Γ(x) = τ
─────────
Γ ⊢ x : τ
```

#### Operatori Aritmetici

```
(T-Add)
Γ ⊢ e₁ : Int    Γ ⊢ e₂ : Int
──────────────────────────────
Γ ⊢ e₁ + e₂ : Int

(T-Add-Float)
Γ ⊢ e₁ : Float    Γ ⊢ e₂ : Float
─────────────────────────────────
Γ ⊢ e₁ + e₂ : Float

(T-Add-Mixed)
Γ ⊢ e₁ : Int    Γ ⊢ e₂ : Float
────────────────────────────────
Γ ⊢ e₁ + e₂ : Float

(T-String-Concat)
Γ ⊢ e₁ : String    Γ ⊢ e₂ : String
────────────────────────────────────
Γ ⊢ e₁ + e₂ : String
```

Similmente per `-`, `*`, `/`.

#### Operatori di Confronto

```
(T-Greater)
Γ ⊢ e₁ : Int    Γ ⊢ e₂ : Int
──────────────────────────────
Γ ⊢ e₁ > e₂ : Boolean
```

Similmente per `<`, `>=`, `<=`, `==`, `!=`.

#### Operatori Logici

```
(T-And)
Γ ⊢ e₁ : Boolean    Γ ⊢ e₂ : Boolean
───────────────────────────────────────
Γ ⊢ e₁ and e₂ : Boolean

(T-Or)
Γ ⊢ e₁ : Boolean    Γ ⊢ e₂ : Boolean
──────────────────────────────────────
Γ ⊢ e₁ or e₂ : Boolean

(T-Not)
Γ ⊢ e : Boolean
─────────────────
Γ ⊢ !e : Boolean
```

#### Applicazione di Funzione

```
(T-FunCall)
Γ(f) = Fun(τ₁,...,τₙ → τᵣ)
Γ ⊢ e₁ : τ₁  ...  Γ ⊢ eₙ : τₙ
────────────────────────────────
Γ ⊢ f(e₁,...,eₙ) : τᵣ
```

#### Accesso a Array

```
(T-ArrayAccess)
Γ ⊢ a : Array<τ>    Γ ⊢ i : Int
─────────────────────────────────
Γ ⊢ a[i] : τ
```

### 2.3 Giudizio di Tipo per Statement

**Giudizio**:
```
Γ ⊢ s : Γ'
```

**Significato**: Lo statement s trasforma l'ambiente Γ in Γ'.

#### Dichiarazione Variabile

```
(T-Declare)
Γ ⊢ e : τ
─────────────────────────────────
Γ ⊢ declare τ x = e : Γ[x ↦ τ]

oppure (senza inizializzazione, variabile non definita):

(T-Declare-Uninit)
─────────────────────────────────
Γ ⊢ declare τ x : Γ[x ↦ τ?]

(τ? rappresenta "dichiarata ma non inizializzata")
```

#### Assegnamento

```
(T-Assign)
Γ(x) = τ
Γ ⊢ e : τ
──────────
Γ ⊢ x = e : Γ

(errore di tipo se tipi non compatibili)
```

#### Blocco

```
(T-Block)
Γ ⊢ s₁ : Γ'
Γ' ⊢ s₂ : Γ''
...
Γ⁽ⁿ⁻¹⁾ ⊢ sₙ : Γⁿ
────────────────────
Γ ⊢ {s₁; s₂; ...; sₙ} : Γⁿ
```

#### Condizionale

```
(T-If)
Γ ⊢ c : Boolean
Γ ⊢ s₁ : Γ'
Γ ⊢ s₂ : Γ'
──────────────────────
Γ ⊢ if c then s₁ else s₂ : Γ'

(entrambi i rami devono avere stesso tipo di output)
```

#### Iterazione

```
(T-While)
Γ ⊢ c : Boolean
Γ ⊢ body : Γ
────────────────────
Γ ⊢ while c do body : Γ

(il body non modifica Γ rispetto ai tipi)
```

#### Dichiarazione Funzione

```
(T-FunDecl)
Γ' = Γ[p₁ ↦ τ₁, ..., pₙ ↦ τₙ]
Γ' ⊢ body : Γ''
──────────────────────────────────
Γ ⊢ function f(p₁:τ₁,...): body : Γ[f ↦ (τ₁,...,τₙ→τᵣ)]
```

## 3. Semantica Operazionale

### 3.1 Valutazione Espressioni (Big-Step Semantics)

**Giudizio**:
```
⟨e, σ⟩ ⇓ v
```

**Significato**: L'espressione e, nello store σ, valuta al valore v.

#### Regole Fondamentali

```
(E-Int)
⟨n, σ⟩ ⇓ n

(E-Float)
⟨f, σ⟩ ⇓ f

(E-String)
⟨"s", σ⟩ ⇓ s

(E-Bool)
⟨true, σ⟩ ⇓ true
⟨false, σ⟩ ⇓ false

(E-Var)
σ(x) = v
─────────
⟨x, σ⟩ ⇓ v

(E-Var-Error)
x ∉ dom(σ)
──────────────────
⟨x, σ⟩ ⇓ RuntimeError("Undefined variable")
```

#### Operazioni Binarie

```
(E-Add-Int)
⟨e₁, σ⟩ ⇓ n₁
⟨e₂, σ⟩ ⇓ n₂
─────────────────────
⟨e₁ + e₂, σ⟩ ⇓ n₁ + n₂

(E-Add-String)
⟨e₁, σ⟩ ⇓ s₁
⟨e₂, σ⟩ ⇓ s₂
──────────────────────
⟨e₁ + e₂, σ⟩ ⇓ s₁ ++ s₂

(E-Greater)
⟨e₁, σ⟩ ⇓ v₁
⟨e₂, σ⟩ ⇓ v₂
────────────────────
⟨e₁ > e₂, σ⟩ ⇓ v₁ > v₂
```

Similmente per altri operatori.

#### Operatori Logici

```
(E-And-True)
⟨e₁, σ⟩ ⇓ true
⟨e₂, σ⟩ ⇓ v₂
─────────────────────
⟨e₁ and e₂, σ⟩ ⇓ v₂

(E-And-False)
⟨e₁, σ⟩ ⇓ false
─────────────────────
⟨e₁ and e₂, σ⟩ ⇓ false

(E-Not)
⟨e, σ⟩ ⇓ v
────────────────────
⟨!e, σ⟩ ⇓ ¬v
```

#### Accesso Array

```
(E-ArrayAccess)
⟨a, σ⟩ ⇓ arr
⟨i, σ⟩ ⇓ idx
0 ≤ idx < len(arr)
─────────────────────
⟨a[i], σ⟩ ⇓ arr[idx]

(E-ArrayAccess-Error)
⟨i, σ⟩ ⇓ idx
idx < 0 ∨ idx ≥ len(arr)
──────────────────────────
⟨a[i], σ⟩ ⇓ RuntimeError("Index out of bounds")
```

### 3.2 Esecuzione Statement (Big-Step Semantics)

**Giudizio**:
```
⟨s, σ⟩ ⇓ σ'
```

**Significato**: Lo statement s, eseguito nello store σ, produce il nuovo store σ'.

#### Dichiarazione

```
(S-Declare)
⟨e, σ⟩ ⇓ v
──────────────────────────
⟨declare τ x = e, σ⟩ ⇓ σ[x ↦ v]

(S-Declare-Uninit)
──────────────────────────
⟨declare τ x, σ⟩ ⇓ σ[x ↦ ⊥]

(⊥ rappresenta "non inizializzato")
```

#### Assegnamento

```
(S-Assign)
⟨e, σ⟩ ⇓ v
──────────────────────────
⟨x = e, σ⟩ ⇓ σ[x ↦ v]
```

#### Blocco

```
(S-Block-Empty)
─────────────────────
⟨{}, σ⟩ ⇓ σ

(S-Block-Cons)
⟨s₁, σ⟩ ⇓ σ'
⟨{s₂; s₃; ...; sₙ}, σ'⟩ ⇓ σ''
──────────────────────────────────
⟨{s₁; s₂; ...; sₙ}, σ⟩ ⇓ σ''
```

#### Condizionale

```
(S-If-True)
⟨c, σ⟩ ⇓ true
⟨s₁, σ⟩ ⇓ σ'
──────────────────────────────
⟨if c then s₁ else s₂, σ⟩ ⇓ σ'

(S-If-False)
⟨c, σ⟩ ⇓ false
⟨s₂, σ⟩ ⇓ σ'
──────────────────────────────
⟨if c then s₁ else s₂, σ⟩ ⇓ σ'
```

#### Iterazione While

```
(S-While-True)
⟨c, σ⟩ ⇓ true
⟨body, σ⟩ ⇓ σ'
⟨while c do body, σ'⟩ ⇓ σ''
───────────────────────────────
⟨while c do body, σ⟩ ⇓ σ''

(S-While-False)
⟨c, σ⟩ ⇓ false
─────────────────────────
⟨while c do body, σ⟩ ⇓ σ
```

#### Iterazione For

For è desugaring in While:

```
for i from start to end step step_val:
  body
≡
{
  declare int i = start
  while i < end or i > end (depending on step_val):
  {
    body
    i = i + step_val
  }
}
```

Formalmente descritto tramite le regole di While.

## 4. Proprietà Dimostrabili

### 4.1 Type Safety

**Teorema (Preservation)**:

Se `Γ ⊢ e : τ` e `⟨e, σ⟩ ⇓ v`, allora esiste un tipo `τ'` tale che `v` ha tipo `τ'` compatibile con `τ`.

**Teorema (Progress)**:

Se `Γ ⊢ e : τ` e tutte le variabili libere di `e` sono definite in `σ`, allora esiste un valore `v` tale che `⟨e, σ⟩ ⇓ v`.

### 4.2 Determinismo

**Teorema (Determinism)**:

Se `⟨e, σ⟩ ⇓ v₁` e `⟨e, σ⟩ ⇓ v₂`, allora `v₁ = v₂`.

L'esecuzione di un'espressione è deterministica.

## 5. Modello di Esecuzione

### 5.1 Environment Stack

```
┌─────────────────────┐
│  Frame n (funzione) │
├─────────────────────┤
│  ...                │
├─────────────────────┤
│  Frame 1 (blocco)   │
├─────────────────────┤
│  Frame 0 (globale)  │
└─────────────────────┘
```

Ogni frame contiene:
- Mapping da identificatori a valori
- Identificatori dichiarati in quel scope

### 5.2 Call Stack e Return

```
Entry into function f(a, b):
  Push new frame
  Bind parameters a, b
  Execute body
  If return statement:
    Pop frame
    Restore previous environment
```

### 5.3 Memory Management

DualCode v1.0:
- Array sono allocati nello heap
- Stringhe sono allocati nello heap
- Garbage collection automatico (reference counting)
- Variabili semplici (int, float, bool) nello stack

## 6. Errori Statici e Runtime

### 6.1 Errori Statici (Type Checking)

```
TypeError:
  - Operazione tra tipi incompatibili
  - Assegnamento a tipo incompatibile
  - Arity mismatch in function call
  - Variable already declared

Esempio:
  declare int x = "hello"  ❌ TypeError
```

### 6.2 Errori Runtime

```
RuntimeError:
  - Variable undefined
  - Variable used before initialization
  - Array index out of bounds
  - Division by zero
  - Null pointer dereference

Esempio:
  show x  (if x declared but not initialized)  ❌ RuntimeError
```

## 7. Equivalenze e Desugaring

DualCode include syntactic sugar che può essere abbattuto:

```
increment x by e   ≡   x = x + e
decrement x by e   ≡   x = x - e
```

## 8. Conclusione

DualCode v1.0 ha una semantica rigorosa e formale che permette:
- **Insegnamento universitario** di interpreti e type systems
- **Correctness proofs** su programmi
- **Static analysis** sul codice
- **Formal verification** delle proprietà

Questa è una base solida per evolversi verso bytecode VM e compilazione.

---

**DualCode v1.0** - Linguaggio formalmente definito 🇮🇹🇬🇧
