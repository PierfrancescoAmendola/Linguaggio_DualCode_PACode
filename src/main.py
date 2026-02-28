"""
DualCode Main Entry Point
Interprete DualCode con supporto per file e REPL.

Pipeline completa:
  Lexer → Parser → TypeChecker → Interpreter
"""

import sys
import os
from pathlib import Path

# Add src to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from lexer import Lexer, LexerError
from parser import Parser, ParseError
from type_checker import DualCodeTypeChecker, TypeEnvironment
from interpreter import Interpreter, RuntimeError as DualCodeRuntimeError
from tokens import Token, TokenType


class DualCode:
    """Classe principale per l'interprete DualCode"""
    
    def __init__(self):
        self.had_error = False
        self.had_runtime_error = False
    
    def run_file(self, filepath: str):
        """Esegue un file DualCode"""
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                source = f.read()
            
            self.run(source)
            
            # Exit code appropriato
            if self.had_error:
                sys.exit(65)
            if self.had_runtime_error:
                sys.exit(70)
        
        except FileNotFoundError:
            print(f"Errore: File '{filepath}' non trovato")
            sys.exit(66)
        except Exception as e:
            print(f"Errore: {e}")
            sys.exit(1)
    
    def run_repl(self):
        """Avvia REPL interattivo"""
        print("🇮🇹🇬🇧 DualCode v1.0 - Interactive REPL")
        print("Linguaggio imperativo bilingue con type checking statico")
        print("Digita 'exit' o 'esci' per uscire")
        print("=" * 60)
        
        interpreter = Interpreter()
        
        while True:
            try:
                line = input(">>> ")
                
                if line.strip() in ('exit', 'esci', 'quit'):
                    print("Arrivederci! 👋")
                    break
                
                if not line.strip():
                    continue
                
                # Esegui il codice
                self.run(line, interpreter)
                
            except KeyboardInterrupt:
                print("\nInterrotto.")
                break
            except EOFError:
                break
    
    def run(self, source: str, interpreter: Interpreter = None):
        """
        Esegue codice DualCode da stringa.
        
        Args:
            source: Codice sorgente
            interpreter: Interprete esistente (per REPL), o None per crearne uno nuovo
        """
        try:
            # Lexer
            lexer = Lexer(source)
            tokens = lexer.tokenize()
            
            # Debug: stampa token se richiesto
            if os.getenv('DUALCODE_DEBUG_TOKENS'):
                self.print_tokens(tokens)
            
            # Parser
            parser = Parser(tokens, source)
            ast = parser.parse()
            
            # Debug: stampa AST se richiesto
            if os.getenv('DUALCODE_DEBUG_AST'):
                self.print_ast(ast)
            
            # Type Checker — Type checking statico preliminare
            type_checker = DualCodeTypeChecker()
            type_checker.current_env = TypeEnvironment()
            
            if not type_checker.check(ast):
                # Ci sono errori di tipo
                for error in type_checker.get_errors():
                    self.report_error(str(error))
                self.had_error = True
                return
            
            # Interpreter — Esecuzione dopo validazione di tipo
            if interpreter is None:
                interpreter = Interpreter()
            
            interpreter.interpret(ast)
            
        except LexerError as e:
            self.report_error(str(e))
            self.had_error = True
        
        except ParseError as e:
            self.report_error(str(e))
            self.had_error = True
        
        except DualCodeRuntimeError as e:
            self.report_error(f"Runtime Error: {e}")
            self.had_runtime_error = True
        
        except Exception as e:
            self.report_error(f"Errore interno: {e}")
            import traceback
            traceback.print_exc()
            self.had_error = True
    
    def report_error(self, message: str):
        """Stampa un messaggio di errore"""
        print(f"❌ {message}", file=sys.stderr)
    
    def print_tokens(self, tokens: list):
        """Stampa i token (debug)"""
        print("\n=== TOKENS ===")
        for token in tokens:
            print(token)
        print()
    
    def print_ast(self, ast):
        """Stampa l'AST (debug) - implementazione base"""
        print("\n=== AST ===")
        print(ast)
        print()


def print_usage():
    """Stampa informazioni sull'utilizzo"""
    print("🇮🇹🇬🇧 DualCode v1.0 - Linguaggio di programmazione bilingue imperativo")
    print("Interpretato con type checking statico preliminare")
    print()
    print("Utilizzo:")
    print("  python main.py                    Avvia REPL interattivo")
    print("  python main.py <file.dual>        Esegue un file DualCode")
    print("  python main.py --help             Mostra questo messaggio")
    print()
    print("Variabili d'ambiente:")
    print("  DUALCODE_DEBUG_TOKENS=1           Stampa i token durante l'esecuzione")
    print("  DUALCODE_DEBUG_AST=1              Stampa l'AST durante l'esecuzione")
    print()
    print("Esempi:")
    print("  python main.py examples/hello.dual")
    print("  python main.py examples/fibonacci.dual")
    print()
    print("File extension: .dual")
    print()


def main():
    """Entry point principale"""
    dualcode = DualCode()
    
    # Nessun argomento → REPL
    if len(sys.argv) == 1:
        dualcode.run_repl()
    
    # Help
    elif sys.argv[1] in ('--help', '-h', 'help'):
        print_usage()
    
    # Esegui file
    else:
        filepath = sys.argv[1]
        
        # Verifica estensione .dual
        if not filepath.endswith('.dual'):
            print(f"⚠️  Warning: Il file non ha estensione .dual (estensione ufficiale)")
        
        dualcode.run_file(filepath)


if __name__ == '__main__':
    main()
