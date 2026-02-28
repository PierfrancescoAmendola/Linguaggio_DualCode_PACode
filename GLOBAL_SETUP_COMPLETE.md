# 🎉 DualCode v1.0 — Global Setup Complete!

Congratulazioni! **DualCode è completamente installato e pronto!** 🚀

## ✅ Status Finale

```
✓ CLI wrapper dual installato in ~/.local/bin/
✓ Progetto completo in ~/.dualcode/v1.0/
✓ PATH configurato con ~/.local/bin/
✓ VS Code extension installata (opzionale)
✓ Tutti i 14 test passano ✅
```

---

## 🚀 Come Usare

### Ovunque nel tuo terminale:

```bash
# Mostra versione
dual --version

# Mostra help
dual --help

# Esegui un programma (con percorso assoluto o relativo)
dual /path/to/program.dual
dual ./examples/hello.dual

# Apri REPL interattivo
dual
```

### Esempio reale:

```bash
# Da qualsiasi directory
cd ~
dual /Users/pierfrancesco/Desktop/LinguaggioDiProgrammazione/examples/hello.dual

# Output:
# Hello, World! 🌍
# Ciao, Mondo! 🇮🇹
# Benvenuto, Pierfrancesco!
```

---

## 📁 Dove è Installato?

**Codice sorgente & esempi:**
```
~/.dualcode/v1.0/
```

**Comando globale:**
```
~/.local/bin/dual
```

**Estensione VS Code (opzionale):**
```
~/.vscode/extensions/dualcode-1.0.0/
```

---

## 🔧 Setup Fatto

### 1️⃣ Script `install.sh`
Lo script ha:
- ✅ Copiato tutto in `~/.dualcode/v1.0/`
- ✅ Creato wrapper `~/.local/bin/dual`
- ✅ Testato che funziona
- ✅ Offerto di installare l'estensione VS Code

### 2️⃣ PATH Configuration
Aggiunto a `~/.zshrc`:
```bash
export PATH="$HOME/.local/bin:$PATH"
```

Questo fa in modo che `dual` sia trovato da qualsiasi directory.

### 3️⃣ CLI Wrapper Smart
Lo script in `~/.local/bin/dual`:
- Conosce dove trovare il vero repo in `~/.dualcode/v1.0/`
- Gestisce path relativi e assoluti
- Supporta `--version`, `--help`, REPL
- Non richiede sudo

---

## 🧪 Test Final di Verifica

Fare tutti questi comandi da directory casuali:

```bash
# Test 1: Version
dual --version
# Output: DualCode v1.0

# Test 2: Help
dual --help
# Output: Help message

# Test 3: Run a program (path assoluto)
dual ~/.dualcode/v1.0/examples/hello.dual
# Output: Hello, World! / Ciao, Mondo!

# Test 4: Run from project directory
cd ~/.dualcode/v1.0
dual examples/fibonacci.dual
# Or: ./dual examples/fibonacci.dual (funziona anche così)

# Test 5: REPL
dual
# Output: Interactive shell
# >>> declare int x = 10
# >>> show x * 2
# 20
# >>> exit
```

---

## 🎨 VS Code Integration

Se hai installato l'estensione VS Code:

1. **Apri VS Code**
2. **Crea un file `test.dual`**
3. **Vedi i colori!**
   - Keywords (declare, if, while) → Colorati
   - Tipi (int, float, string) → Colorati
   - Stringhe → Rosso
   - Numeri → Marrone

4. **Prova code snippets:**
   - Digita `func` + Tab → Template di function
   - Digita `if` + Tab → Template di if
   - Digita `for` + Tab → Template di for loop

---

## 🔄 Disinstallazione (se necessario)

```bash
cd /Users/pierfrancesco/Desktop/LinguaggioDiProgrammazione
./install.sh --uninstall
```

Questo rimuove:
- ✓ `~/.dualcode/`
- ✓ `~/.local/bin/dual`

---

## 📚 Documentazione

- **[QUICKSTART.md](QUICKSTART.md)** — 30 secondi per iniziare
- **[INSTALLATION.md](INSTALLATION.md)** — Guida dettagliata (MacOS/Linux/Windows)
- **[docs/LANGUAGE_SPEC.md](docs/LANGUAGE_SPEC.md)** — Specifica linguaggio
- **[docs/GRAMMAR.md](docs/GRAMMAR.md)** — Grammatica EBNF
- **[docs/FORMAL_SEMANTICS.md](docs/FORMAL_SEMANTICS.md)** — Matematica formale
- **[README.md](README.md)** — Info generali
- **[PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)** — Architettura del progetto

---

## 💡 Suggerimenti Utili

### Variabili di debug

```bash
# Mostra i Token durante parsing
DUALCODE_DEBUG_TOKENS=1 dual program.dual

# Mostra AST durante parsing
DUALCODE_DEBUG_AST=1 dual program.dual

# Entrambi
DUALCODE_DEBUG_TOKENS=1 DUALCODE_DEBUG_AST=1 dual program.dual
```

### Alias utile (opzionale)

Aggiungere a `~/.zshrc`:
```bash
alias dc="dual"              # Shortcut
```

Poi ricarica:
```bash
source ~/.zshrc
dc --version                 # Più corto!
```

---

## 📊 Statistiche Finali

| Voce | Dettagli |
|---|---|
| **Linguaggio** | Python 3.8+ |
| **Estensione file** | `.dual` |
| **CLI** | `dual` (globale) |
| **Locazione** | `~/.dualcode/v1.0/` |
| **Tipo di linguaggio** | Imperativo, Bilinguide (IT/EN) |
| **Type system** | Statico (Type Checker integrato) |
| **Semantica** | Big-Step operazionale (formale) |
| **Esempi** | 7 programmi inclusi |
| **Documentazione** | Specifica, Grammatica, Semantica formale |
| **Tests** | 14 automated ✅ |
| **Status** | Production Ready |

---

## 🎓 Prossimi Step

1. ✅ Leggi [QUICKSTART.md](QUICKSTART.md)
2. ✅ Studia gli [examples/](~/.dualcode/v1.0/examples/)
3. ✅ Prova il REPL: `dual`
4. ✅ Consulta [docs/LANGUAGE_SPEC.md](~/.dualcode/v1.0/docs/LANGUAGE_SPEC.md)
5. ✅ Crea i tuoi programmi `.dual`

---

## 🆚 Comandi di Utilizzo Rapido

```bash
# Mostra la versione
dual -v

# Mostra l'help
dual -h

# Esegui un file
dual path/to/file.dual

# REPL
dual

# Esegui con debug token
DUALCODE_DEBUG_TOKENS=1 dual file.dual
```

---

**🇮🇹🇬🇧 DualCode v1.0 è ufficialmente pronto per l'uso!**

**Buona programmazione! 🚀**

Per problemi o domande, vedi [INSTALLATION.md](INSTALLATION.md) o [README.md](README.md)
