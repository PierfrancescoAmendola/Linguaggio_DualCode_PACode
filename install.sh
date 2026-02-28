#!/bin/bash
#
# DualCode Installation Script
# Installa DualCode globalmente in modo che funzioni da qualsiasi directory
#
# Uso: ./install.sh [--uninstall]
#

set -e

# Colori
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

# Verifica che bash sia disponibile
if [ -z "$BASH_VERSION" ]; then
    echo -e "${RED}❌ Questo script richiede bash${NC}"
    exit 1
fi

# Uninstall mode
if [ "$1" = "--uninstall" ]; then
    echo -e "${YELLOW}🗑️  Disinstallazione di DualCode...${NC}"
    
    if [ -L ~/.local/bin/dual ] || [ -f ~/.local/bin/dual ]; then
        rm ~/.local/bin/dual 2>/dev/null || true
        echo -e "${GREEN}✓ Rimosso ~/.local/bin/dual${NC}"
    fi
    
    if [ -d ~/.dualcode ]; then
        rm -rf ~/.dualcode
        echo -e "${GREEN}✓ Rimosso ~/.dualcode${NC}"
    fi
    
    echo -e "${GREEN}✓ DualCode disinstallato${NC}"
    exit 0
fi

echo -e "${BLUE}================================${NC}"
echo -e "${BLUE}  DualCode v1.0 Installation${NC}"
echo -e "${BLUE}================================${NC}\n"

# Verifica se è già installato
if [ -L ~/.local/bin/dual ] || [ -f ~/.local/bin/dual ]; then
    echo -e "${YELLOW}⚠️  DualCode è già installato${NC}"
    echo "Per reinstallare, esegui: ./install.sh --uninstall && ./install.sh"
    exit 0
fi

# Verifica che questo script sia nella root di DualCode
if [ ! -f "src/main.py" ] || [ ! -f "dual" ]; then
    echo -e "${RED}❌ Errore: Esegui questo script dalla root di DualCode${NC}"
    echo "Es: cd /path/to/DualCode && ./install.sh"
    exit 1
fi

# Step 1: Copia il progetto in ~/.dualcode
echo -n "📦 Copiando DualCode in ~/.dualcode... "
mkdir -p ~/.dualcode
cp -r . ~/.dualcode/v1.0

echo -e "${GREEN}✓${NC}"

# Step 2: Crea uno script wrapper in ~/.local/bin/dual
echo -n "🔗 Creando script in ~/.local/bin/dual... "

# Crea directory se non esiste
mkdir -p ~/.local/bin

# Crea uno script wrapper che conosce il vero path
tee ~/.local/bin/dual > /dev/null << 'WRAPPER_EOF'
#!/bin/bash
# DualCode Global Wrapper
# Questo script è creato da install.sh e punto al vero percorso di DualCode

DUALCODE_HOME="${HOME}/.dualcode/v1.0"
PYTHON_INTERPRETER="${PYTHON_INTERPRETER:-python3}"

# Verifica che DualCode sia installato
if [ ! -f "$DUALCODE_HOME/src/main.py" ]; then
    echo "❌ Errore: DualCode non trovato in $DUALCODE_HOME"
    echo "Reinstalla con: cd /path/to/dualcode && ./install.sh"
    exit 1
fi

# Gestisci --version
if [ "$1" = "--version" ] || [ "$1" = "-v" ]; then
    echo "DualCode v1.0"
    echo "Python: $($PYTHON_INTERPRETER --version 2>&1)"
    exit 0
fi

# Gestisci --help
if [ "$1" = "--help" ] || [ "$1" = "-h" ]; then
    cat << 'EOF'
DualCode v1.0 — Bilingual Educational Programming Language

UTILIZZO:
  dual [FILE.dual]              Esegui un programma DualCode
  dual                          Apri REPL interattivo
  dual --help, -h               Mostra questo aiuto
  dual --version, -v            Mostra versione

ESEMPI:
  dual hello.dual               Esegui hello.dual
  dual                          Apri shell interattiva
  dual examples/fibonacci.dual  Esegui esempio Fibonacci

VARIABILI D'AMBIENTE:
  DUALCODE_DEBUG_TOKENS=1       Mostra token durante parsing
  DUALCODE_DEBUG_AST=1          Mostra AST durante parsing

DOCUMENTAZIONE:
  Consulta docs/ per la specifica completa del linguaggio

ESTENSIONE FILE:
  I programmi DualCode usano l'estensione .dual

PER ULTERIORI INFO:
  Vedi README.md e QUICKSTART.md
EOF
    exit 0
fi

# Converti path relativi in assoluti
if [ -n "$1" ] && [ ! -z "$1" ]; then
    if [[ ! "$1" =~ ^- ]] && [ -f "$1" ]; then
        ARG1="$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"
        shift
        cd "$DUALCODE_HOME/src"
        exec "$PYTHON_INTERPRETER" main.py "$ARG1" "$@"
    fi
fi

# Esegui REPL o altri comandi
cd "$DUALCODE_HOME/src"
exec "$PYTHON_INTERPRETER" main.py "$@"
WRAPPER_EOF

# Rendi lo script eseguibile
chmod +x ~/.local/bin/dual

echo -e "${GREEN}✓${NC}"

# Step 3: Verifica che funzioni
echo -n "🧪 Testando installazione... "
if ~/.local/bin/dual --version &> /dev/null; then
    echo -e "${GREEN}✓${NC}"
else
    echo -e "${RED}✗${NC}"
    echo "Per helpare, esegui: dual --help"
fi

# Step 4: Installa VS Code extension (opzionale)
echo ""
echo -e "${YELLOW}? Vuoi installare l'estensione VS Code?${NC}"
echo "  press 'y' per installare, altro per saltare"
read -r -n 1 -p "> " choice
echo ""

if [[ "$choice" =~ [yY] ]]; then
    echo -n "📦 Installando VS Code extension... "
    mkdir -p ~/.vscode/extensions/dualcode-1.0.0
    cp -r ~/.dualcode/v1.0/{syntaxes,snippets,extension.js,package.json,language-configuration.json} ~/.vscode/extensions/dualcode-1.0.0/
    echo -e "${GREEN}✓${NC}"
    echo -e "${BLUE}💡 Riavvia VS Code per attivare l'estensione${NC}"
fi

echo ""
echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}✓ DualCode v1.0 installato con successo!${NC}"
echo -e "${GREEN}========================================${NC}"
echo ""
echo "📦 Installazione: ~/.dualcode/v1.0"
echo "🔗 Comando: ~/.local/bin/dual"
echo ""
echo "Prossimi step:"
echo "  1. Assicurati che ~/.local/bin sia nel PATH:"
echo "     echo \$PATH | grep -q ~/.local/bin || echo 'Aggiungi ~/.local/bin al PATH'"
echo "  2. Apri un terminale nuovo oppure: source ~/.bashrc"
echo "  3. Prova: dual --version"
echo "  4. Prova: dual --help"
echo "  5. Esegui un programma: dual examples/hello.dual"
echo ""
echo "Per disinstallare: ./install.sh --uninstall"
echo ""
