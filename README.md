# 🌐 DualCode & PACode - Linguaggi Bilingue per l'Insegnamento

**DualCode** e **PACode** sono linguaggi di programmazione didattici che supportano sintassi in **Italiano** e **Inglese**, anche mescolate nello stesso script. DualCode permette inoltre l'integrazione di comandi Bash per operazioni avanzate.

---

## 📦 Requisiti di Sistema

- **Python 3.8+** (richiesto)
- **Git** (per clonare il repository)
- **VS Code** (opzionale, per syntax highlighting)
- **Sistema Operativo**: macOS, Linux o Windows (con WSL)

---

## 🔧 Installazione Completa

### 1. Installa Python

**macOS**:
```bash
# Verifica se Python è già installato
python3 --version

# Se non installato, installa con Homebrew
brew install python3
```

**Linux (Ubuntu/Debian)**:
```bash
sudo apt update
sudo apt install python3 python3-pip
```

**Windows**:
- Scarica Python da [python.org](https://www.python.org/downloads/)
- Durante l'installazione, seleziona "Add Python to PATH"

### 2. Clona il Repository

```bash
# Clona il progetto da GitHub
git clone https://github.com/PierfrancescoAmendola/Linguaggio_DualCode_PACode.git

# Entra nella directory
cd Linguaggio_DualCode_PACode
```

### 3. Rendi Eseguibili gli Script

```bash
# Rendi eseguibili gli interpreti
chmod +x dual pa install.sh
```

### 4. (Opzionale) Installa l'Estensione VS Code

```bash
# Esegui lo script di installazione automatica
./install.sh
```

Questo installerà:
- ✅ Syntax highlighting per file `.dual`, `.dc` e `.pa`
- ✅ Icone personalizzate per i file
- ✅ Snippet di codice
- ✅ Configurazione del linguaggio

---

## 🚀 Come Eseguire i Programmi

### Eseguire File DualCode (.dual o .dc)

```bash
# Sintassi base
./dual nome_file.dual

# Esempi pratici
./dual examples/hello.dual
./dual examples/fibonacci.dual
./dual examples/sorting.dual
```

### Eseguire File PACode (.pa)

```bash
# Sintassi base
./pa nome_file.pa

# Esempi pratici
./pa examples/hello.pa
./pa examples/arrays.pa
./pa examples/functions.pa
```

### Dalla Directory Corrente

Se sei già nella cartella `examples/`:
```bash
cd examples
../dual fibonacci.dual
../pa fibonacci.pa
```

### Esecuzione Diretta con Python

Se preferisci non usare gli script wrapper:
```bash
# DualCode/PACode
python3 src/main.py nome_file.dual
python3 src/main.py nome_file.pa

# Con percorso assoluto
python3 src/main.py /percorso/completo/file.dual
```

---

## 🎯 Primi Passi - Quick Start

### 1. Crea il Tuo Primo Programma

Crea un file chiamato `hello.pa`:

```dualcode
# Mio primo programma
dichiara string nome = "Mario"
mostra "Ciao, " + nome + "!"

declare int età = 20
se età > 18 allora: {
    print "Sei maggiorenne"
}
```

### 2. Eseguilo

```bash
./pa hello.pa
```

**Output**:
```
Ciao, Mario!
Sei maggiorenne
```

### 3. Esplora gli Esempi

Il repository include molti esempi nella cartella `examples/`:

```bash
# Esempio di array
./pa examples/arrays.pa

# Fibonacci
./dual examples/fibonacci.dual

# Funzioni
./pa examples/functions.pa

# Integrazione Bash (solo DualCode)
./dual examples/bash_mixed_demo.dual
```

---

## 🚀 Esecuzione Rapida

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

---

## ✅ Verifica dell'Installazione

Dopo l'installazione, verifica che tutto funzioni correttamente:

```bash
# Verifica Python
python3 --version
# Output atteso: Python 3.8.x o superiore

# Verifica che gli script siano eseguibili
ls -la dual pa
# Dovrebbero avere il flag 'x' (eseguibile)

# Testa un programma di esempio
./dual examples/hello.dual

# Se tutto funziona, vedrai l'output del programma!
```

### Script di Verifica Automatica

```bash
# Esegui lo script di verifica
./verify-setup.sh
```

Questo controllerà:
- ✅ Python installato e versione corretta
- ✅ Script eseguibili
- ✅ File sorgente presenti
- ✅ Estensione VS Code (se installata)

---

## 🐛 Risoluzione Problemi

### Errore: "Permission denied"

```bash
# Soluzione: rendi eseguibili gli script
chmod +x dual pa
```

### Errore: "python3: command not found"

```bash
# macOS
brew install python3

# Linux
sudo apt install python3
```

### Errore: "No such file or directory"

Assicurati di:
1. Essere nella directory del progetto
2. Usare il percorso corretto del file

```bash
# Controlla dove sei
pwd

# Vai nella directory del progetto
cd /percorso/verso/Linguaggio_DualCode_PACode

# Poi esegui
./dual examples/hello.dual
```

### L'estensione VS Code non funziona

```bash
# Reinstalla l'estensione
./install.sh

# Oppure riavvia VS Code
# Comando: Cmd+Q (macOS) o chiudi e riapri
```

---

## 🔧 Uso Avanzato

### Esecuzione Diretta dei Moduli Python

```bash
# Esegui l'interprete con opzioni avanzate
python3 -m src.main examples/fibonacci.dual

# Con percorsi relativi
python3 src/main.py ./mio_programma.pa
```

### Integrazione in Python

Puoi importare e usare l'interprete nei tuoi progetti Python:

```python
import sys
sys.path.append('./src')

from lexer import Lexer
from parser import Parser
from interpreter import Interpreter

# Codice DualCode/PACode
code = """
dichiara int x = 42
mostra x
"""

# Esegui
lexer = Lexer(code)
tokens = lexer.tokenize()
parser = Parser(tokens)
ast = parser.parse()
interpreter = Interpreter()
result = interpreter.interpret(ast)

print("Esecuzione completata!")
```

### Debug e Analisi

```bash
# Aggiungi print statements nel codice sorgente
# Modifica src/interpreter.py per vedere il flusso di esecuzione

# Oppure usa il debugger Python
python3 -m pdb src/main.py examples/test.pa
```

---

## 📁 Struttura del Progetto

```
Linguaggio_DualCode_PACode/
├── dual                    # Script per eseguire file DualCode
├── pa                      # Script per eseguire file PACode  
├── install.sh             # Installa estensione VS Code
├── verify-setup.sh        # Verifica installazione
├── src/                   # Codice sorgente interprete
│   ├── main.py           # Entry point
│   ├── lexer.py          # Analizzatore lessicale
│   ├── parser.py         # Parser
│   ├── interpreter.py    # Interprete
│   ├── type_checker.py   # Type checker
│   └── ...
├── examples/              # Programmi di esempio
│   ├── hello.dual
│   ├── fibonacci.pa
│   ├── arrays.pa
│   └── ...
├── docs/                  # Documentazione
│   ├── GRAMMAR.md
│   ├── LANGUAGE_SPEC.md
│   └── ...
├── syntaxes/             # Syntax highlighting
│   └── dualcode.tmLanguage.json
└── README.md             # Questo file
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

---

## 📚 Programmi di Esempio Disponibili

Nel repository troverai molti esempi nella cartella `examples/`:

### Esempi Base
- **hello.pa / hello.dual** - Il classico "Hello World"
- **testSum.pa** - Somma di numeri
- **arrays.pa** - Operazioni con array

### Esempi Intermedi
- **fibonacci.pa / fibonacci.dual** - Sequenza di Fibonacci
- **sorting.pa / sorting.dual** - Algoritmi di ordinamento
- **functions.pa / functions.dual** - Definizione e uso di funzioni

### Esempi Avanzati
- **complete.pa / complete.dual** - Programma completo con tutte le funzionalità
- **bash_mixed_demo.dual** - Integrazione DualCode + Bash
- **test_bash_blocks.dual** - Blocchi Bash avanzati

### Come Usare gli Esempi

```bash
# Naviga nella cartella esempi
cd examples

# Esegui un esempio
../dual fibonacci.dual
../pa arrays.pa

# Oppure dalla directory principale
./dual examples/complete.dual
```

---

## 💡 Esempi di Codice Utili

### Esempio 1: Calcolatrice Semplice

```dualcode
dichiara int a = 15
dichiara int b = 7

mostra "Somma: " + (a + b)
mostra "Differenza: " + (a - b)
mostra "Prodotto: " + (a * b)
mostra "Divisione: " + (a / b)
```

**Esegui**: Salva come `calc.pa` e esegui con `./pa calc.pa`

### Esempio 2: Controllo Età

```dualcode
dichiara int età = 0
mostra "Inserisci la tua età:"
leggi età

se età >= 18 allora: {
    stampa "Puoi votare!"
}
altrimenti: {
    mostra "Devi aspettare ancora " + (18 - età) + " anni"
}
```

### Esempio 3: Tabellina

```dualcode
declare int numero = 5
declare int i = 1

ripeti 10 volte {
    mostra numero + " x " + i + " = " + (numero * i)
    i = i + 1
}
```

### Esempio 4: DualCode con Bash

```dualcode
mostra "File nella directory corrente:"

bash {
    ls -la
}

dichiara string output = ""
bash {
    output=$(date)
    echo "La data di oggi è: $output"
}
```

---

## ❓ FAQ - Domande Frequenti

### Ho bisogno di IDE specifici?

No! Puoi usare qualsiasi editor di testo. VS Code è consigliato per il syntax highlighting, ma non è obbligatorio.

### Posso mixare italiano e inglese?

Sì! Puoi usare parole chiave italiane e inglesi nello stesso programma:

```dualcode
initialize int x = 10
se x > 5 then: {
    print "Funziona!"
}
```

### Funziona su Windows?

Sì, ma è consigliato usare **WSL (Windows Subsystem for Linux)** per la migliore esperienza, specialmente per i blocchi Bash in DualCode.

### Come aggiorno il progetto?

```bash
cd Linguaggio_DualCode_PACode
git pull origin main
```

### Posso contribuire al progetto?

Assolutamente! Fai una fork del repository, apporta le modifiche e crea una Pull Request su GitHub.

---

## 🛣️ Roadmap Futuri Sviluppi

- ✅ Supporto bilingue Italiano/Inglese
- ✅ Array e operazioni
- ✅ Funzioni personalizzate
- ✅ Integrazione Bash (DualCode)
- ✅ Type checking statico
- [ ] Accesso elementi array con indice: `lista[0]`
- [ ] For-each per array
- [ ] Boolean type esplicito
- [ ] Operatori logici (`and`, `or`, `not`)
- [ ] Modulo/resto (`%`)
- [ ] Import/export moduli
- [ ] REPL interattivo
- [ ] Debugger integrato

---

## 🌐 Collegamenti

- **Repository GitHub**: [Linguaggio_DualCode_PACode](https://github.com/PierfrancescoAmendola/Linguaggio_DualCode_PACode.git)
- **Documentazione Completa**: Vedi cartella `docs/`
- **Grammatica Formale**: `docs/GRAMMAR.md`
- **Specifiche del Linguaggio**: `docs/LANGUAGE_SPEC.md`

---

## 📄 Licenza

Progetto didattico open source - Usa liberamente per l'insegnamento!

## 👨‍💻 Autore

**Pierfrancesco Amendola**

Interpreti creati per facilitare l'apprendimento della programmazione attraverso linguaggi naturali e intuitivi.

---

## 🤝 Contribuire

Contributi benvenuti! Per contribuire:

1. Fai una fork del progetto
2. Crea un branch per la tua feature (`git checkout -b feature/NuovaFeature`)
3. Commit le modifiche (`git commit -m 'Aggiunta NuovaFeature'`)
4. Push al branch (`git push origin feature/NuovaFeature`)
5. Apri una Pull Request

---

## 📞 Supporto

Per problemi o domande:
- Apri una **Issue** su GitHub
- Consulta la documentazione in `docs/`
- Controlla gli esempi in `examples/`

---

**Buon coding! 🚀**

*Impara a programmare nel modo più naturale possibile.*
