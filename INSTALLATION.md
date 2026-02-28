# 🚀 Guida Installazione DualCode v1.0

## 📌 Prerequisiti

- **Python 3.8+** (per l'interprete)
- **VS Code** (consigliato per l'editing con syntax highlighting)
- **Terminale/Shell** (macOS/Linux: bash; Windows: PowerShell)

---

## ⚡ Quickstart (3 step)

### 1️⃣ Installa il CLI Wrapper `dual`

#### macOS/Linux

```bash
# Nel terminale, vai alla cartella del progetto
cd /Users/pierfrancesco/Desktop/LinguaggioDiProgrammazione

# Copia lo script nella cartella bin (global)
sudo cp dual /usr/local/bin/dual

# Verifica che funziona
dual --version
```

**Output atteso:**
```
DualCode v1.0
Python: Python 3.x.x
```

#### Windows PowerShell

```powershell
# Copia il file wrapper
Copy-Item "dual" -Destination "$PROFILE\..\dual.ps1"

# Crea alias
Add-Content $PROFILE "`nSet-Alias -Name dual -Value '$PROFILE\..\dual.ps1'"

# Ricarica il profilo
. $PROFILE
```

---

### 2️⃣ Installa l'Estensione VS Code

#### Opzione A: Manuale (Consigliato)

```bash
# Copia la cartella estensione
cp -r /Users/pierfrancesco/Desktop/LinguaggioDiProgrammazione ~/.vscode/extensions/dualcode-1.0.0
```

#### Opzione B: VS Code Extension Marketplace (futuro)

Quando pubblicheremo su marketplace:
1. Apri VS Code
2. Vai a Extensions (Ctrl+Shift+X)
3. Cerca "DualCode"
4. Installa

---

### 3️⃣ Verifica l'Installazione

```bash
# Prova il CLI
dual examples/hello.dual

# Output atteso:
# Hello, World!
# Ciao, Mondo!
```

---

## 📖 Uso del CLI Wrapper `dual`

### Esegui un file

```bash
dual hello.dual
dual examples/fibonacci.dual
dual /path/to/program.dual
```

### Apri REPL interattivo

```bash
dual
```

Poi digita comandi:
```
>>> declare int x = 10
>>> show x * 2
20
>>> exit
```

### Mostra help

```bash
dual --help
```

### Mostra versione

```bash
dual --version
```

---

## 🎨 Syntax Highlighting in VS Code

Una volta installata l'estensione, i tuoi file `.dual` avranno:

✅ **Keywords colorati**
```dualcode
declare int x = 10      // 'declare', 'int' sono colorati
if (x > 5) {            // 'if' è colorato
    show "grande"       // 'show' è colorato
}
```

✅ **Diversi colori per diversi elementi:**
- **Keywords** (declare, if, while, function) → Blu/Viola
- **Types** (int, float, string) → Verde
- **Strings** ("hello") → Rosso
- **Numbers** (10, 3.14) → Marrone/Arancione
- **Comments** (// ...) → Grigio

✅ **Code Completion** — Digita `func` e premi Tab per lo snippet `function`

---

## 🔧 Variabili d'Ambiente

### Debug Mode

```bash
# Mostra i Token durante parsing
DUALCODE_DEBUG_TOKENS=1 dual program.dual

# Mostra AST durante parsing
DUALCODE_DEBUG_AST=1 dual program.dual

# Entrambi
DUALCODE_DEBUG_TOKENS=1 DUALCODE_DEBUG_AST=1 dual program.dual
```

### Custom Python Interpreter

```bash
# Se hai Python installato con nome diverso
PYTHON_INTERPRETER=python3.9 dual program.dual
```

---

## 📁 File di Configurazione

Dopo l'installazione la struttura è:

```
DualCode/
├── dual                          ← CLI Wrapper (chmod +x)
├── package.json                  ← Metadati estensione VS Code
├── language-configuration.json   ← Config linguaggio VS Code
├── extension.js                  ← Logica estensione
├── syntaxes/
│   └── dualcode.tmLanguage.json  ← Syntax highlighting rules
├── snippets/
│   └── dualcode.json             ← Code snippets
├── src/
│   ├── main.py
│   ├── lexer.py
│   ├── parser.py
│   └── ...
└── examples/
    └── *.dual
```

---

## ❌ Troubleshooting

### Problema: "command not found: dual"

**Soluzione:**
```bash
# Verifica che sia in /usr/local/bin
ls -la /usr/local/bin/dual

# Se non è lì, reinstalla
sudo cp dual /usr/local/bin/dual

# Se hai problemi di permessi
sudo chmod +x /usr/local/bin/dual
```

### Problema: "python3 not found"

**Soluzione:**
```bash
# Installa Python
brew install python3    # macOS
sudo apt install python3  # Ubuntu/Debian

# O specifica il path
PYTHON_INTERPRETER=/usr/bin/python3 dual program.dual
```

### Problema: Syntax highlighting non funziona in VS Code

**Soluzione:**
1. Apri Command Palette (Cmd+Shift+P)
2. Cerca "Developer: Reload Window"
3. Premi Enter
4. Se ancora non funziona, disinstalla e reinstalla l'estensione

### Problema: Extension non appare in VS Code

**Soluzione:**
```bash
# Verifica che sia nella cartella giusta
ls ~/.vscode/extensions/dualcode*

# Se non esiste, reinstalla
cp -r /path/to/DualCode ~/.vscode/extensions/dualcode-1.0.0

# Ricarica VS Code
```

---

## 🎓 Prossimi Passi

1. ✅ Leggi [QUICKSTART.md](QUICKSTART.md) per imparare il linguaggio
2. ✅ Consulta [docs/LANGUAGE_SPEC.md](docs/LANGUAGE_SPEC.md) per la specifica completa
3. ✅ Studia gli [examples/](examples/) per vedere come scrivere codice
4. ✅ Leggi [docs/FORMAL_SEMANTICS.md](docs/FORMAL_SEMANTICS.md) per la teoria

---

## 📞 Help & Feedback

```bash
# Mostra help
dual --help

# Mostra versione
dual --version

# Apri REPL per provare
dual
```

---

**🇮🇹🇬🇧 DualCode v1.0** — Linguaggio di programmazione bilingue educativo

**Installazione completata! Buona programmazione! 🚀**
