# Bash Code Blocks - Feature Documentation

## Overview

Il linguaggio Dual ora supporta **blocchi di codice bash puro** dentro i file `.dual`, permettendoti di mescolare la sintassi Dual con script bash nativi.

## Sintassi

```dual
bash:
{
    # Qualsiasi codice bash valido qui
    echo "Hello from bash!"
    if [ "$USER" == "root" ]; then
        echo "Running as root"
    fi
}
```

## Caratteristiche

- **Sintassi bash preservata**: Tutto dentro `bash: { ... }` è eseguito come bash puro
- **Nessuna tokenizzazione**: Caratteri speciali bash (`|`, `>`, `<`, `$`, ecc.) funzionano nativamente
- **Multi-linea supportato**: Puoi scrivere script bash complessi
- **Integrazione perfetta**: Mescola liberamente codice Dual e bash nello stesso file

## Esempi

### Esempio 1: Comandi di Sistema

```dual
declare string nome = "Mario"
show nome

bash:
{
    echo "System info:"
    uname -a
    pwd
}

show "Dual code continues here"
```

### Esempio 2: Bash If/Else

```dual
bash:
{
    if [ -d "/tmp" ];  then
        echo "/tmp exists"
    else
        echo "/tmp missing"
    fi
}
```

### Esempio 3: Bash Loops

```dual
bash:
{
    for i in 1 2 3 4 5; do
        echo "Number: $i"
    done
}
```

### Esempio 4: Pipes e Redirection

```dual
bash:
{
    echo "test data" > /tmp/test.txt
    cat /tmp/test.txt | grep "test"
    rm /tmp/test.txt
}
```

### Esempio 5: Variabili Bash

```dual
bash:
{
    nome="Luigi"
    età=30
    
    if [ "$nome" == "Luigi" ]; then
        echo "Ciao $nome, hai $età anni"
    fi
}
```

## Differenza con `system` / `bash` commands

Ci sono due modi per eseguire bash in Dual:

### 1. Comandi singoli con `system` / `bash`

```dual
system "ls -la"
bash "mkdir /tmp/test"
```

- Per **comandi singoli**
- Passati come **stringhe**
- Utile per operazioni semplici

### 2. Blocchi bash completi con `bash:`

```dual
bash:
{
    for file in *.txt; do
        echo "Processing $file"
        cat "$file" | wc -l
    done
}
```

- Per **script multi-linea complessi**
- **Sintassi bash nativa** completa
- Supporta **if/else, loops, pipes, redirection, variabili bash**
- Ideale per automazione avanzata

## Timeout & Errori

- **Timeout**: 30 secondi per blocco
- **Output**: Catturato e stampato automaticamente
- **Errori**: Stampati su stderr
- **Exit code**: Ritornato dal blocco

## Note Importanti

1. **Scope separato**: Le variabili bash NON sono condivise con le variabili Dual
2. **Esecuzione shell**: Eseguito con `bash -c`, quindi tutte le feature bash sono disponibili
3. **Sicurezza**: Stessi rischi di sicurezza dell'esecuzione bash diretta

## Esempi Completi

Vedi:
- `examples/test_bash_blocks.dual` - Test di base
- `examples/bash_mixed_demo.dual` - Demo completa mixing Dual + bash
- `examples/test_bash_pipes.dual` - Test con pipes

## Syntax Highlighting

VS Code colorerà automaticamente:
- `bash` keyword
- `:` dopo bash
- `{` e `}` per delimitare il blocco

Il codice dentro il blocco avrà colori base (non syntax highlighting bash completo, ma funziona perfettamente).
