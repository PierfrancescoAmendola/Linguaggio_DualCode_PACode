"""
DualCode Symbol Table
Gestisce scope, variabili, funzioni e type checking durante l'esecuzione.
"""

from typing import Dict, Optional, Any, List
from type_system import Type, TypeInfo
from dataclasses import dataclass


@dataclass
class Symbol:
    """
    Rappresenta un simbolo (variabile o funzione) nella symbol table.
    """
    name: str
    type_info: TypeInfo
    value: Any = None
    is_function: bool = False
    parameters: Optional[List[str]] = None
    scope_level: int = 0
    is_initialized: bool = False
    
    def __repr__(self):
        if self.is_function:
            params = ", ".join(self.parameters) if self.parameters else ""
            return f"Symbol({self.name}({params}): function)"
        return f"Symbol({self.name}: {self.type_info}, initialized={self.is_initialized})"


class SymbolTableError(Exception):
    """Eccezione per errori nella symbol table"""
    pass


class SymbolTable:
    """
    Symbol Table con supporto per scope annidati (stack di scope).
    
    Gestisce:
    - Dichiarazione variabili
    - Lookup variabili (con ricerca nei scope parent)
    - Scope nesting (funzioni, blocchi)
    - Type checking
    """
    
    def __init__(self):
        # Stack di scope - ogni scope è un dizionario nome -> Symbol
        self.scopes: List[Dict[str, Symbol]] = [{}]  # Global scope
        self.current_scope_level = 0
    
    def enter_scope(self):
        """Entra in un nuovo scope (funzione, blocco, etc.)"""
        self.scopes.append({})
        self.current_scope_level += 1
    
    def exit_scope(self):
        """Esce dallo scope corrente"""
        if self.current_scope_level == 0:
            raise SymbolTableError("Impossibile uscire dal global scope")
        self.scopes.pop()
        self.current_scope_level -= 1
    
    def declare(self, name: str, type_info: TypeInfo, 
                value: Any = None, is_function: bool = False,
                parameters: Optional[List[str]] = None) -> Symbol:
        """
        Dichiara una nuova variabile o funzione nello scope corrente.
        
        Raises:
            SymbolTableError: Se il simbolo è già dichiarato nello stesso scope
        """
        current_scope = self.scopes[self.current_scope_level]
        
        # Verifica che non esista già nello scope corrente
        if name in current_scope:
            raise SymbolTableError(
                f"Simbolo '{name}' già dichiarato in questo scope"
            )
        
        symbol = Symbol(
            name=name,
            type_info=type_info,
            value=value,
            is_function=is_function,
            parameters=parameters,
            scope_level=self.current_scope_level,
            is_initialized=(value is not None)
        )
        
        current_scope[name] = symbol
        return symbol
    
    def lookup(self, name: str) -> Optional[Symbol]:
        """
        Cerca un simbolo partendo dallo scope corrente e risalendo verso il global.
        
        Returns:
            Symbol se trovato, None altrimenti
        """
        # Cerca dallo scope corrente verso il global
        for i in range(self.current_scope_level, -1, -1):
            if name in self.scopes[i]:
                return self.scopes[i][name]
        return None
    
    def lookup_current_scope(self, name: str) -> Optional[Symbol]:
        """
        Cerca un simbolo solo nello scope corrente.
        """
        return self.scopes[self.current_scope_level].get(name)
    
    def assign(self, name: str, value: Any):
        """
        Assegna un valore a una variabile esistente.
        
        Raises:
            SymbolTableError: Se la variabile non esiste
        """
        symbol = self.lookup(name)
        if symbol is None:
            raise SymbolTableError(f"Variabile '{name}' non dichiarata")
        
        if symbol.is_function:
            raise SymbolTableError(f"'{name}' è una funzione, non può essere riassegnata")
        
        symbol.value = value
        symbol.is_initialized = True
    
    def get(self, name: str) -> Any:
        """
        Ottiene il valore di una variabile.
        
        Raises:
            SymbolTableError: Se la variabile non esiste o non è inizializzata
        """
        symbol = self.lookup(name)
        if symbol is None:
            raise SymbolTableError(f"Variabile '{name}' non dichiarata")
        
        if not symbol.is_initialized and not symbol.is_function:
            raise SymbolTableError(f"Variabile '{name}' usata prima dell'inizializzazione")
        
        return symbol.value
    
    def get_type(self, name: str) -> Optional[TypeInfo]:
        """Restituisce il tipo di una variabile/funzione"""
        symbol = self.lookup(name)
        return symbol.type_info if symbol else None
    
    def exists(self, name: str) -> bool:
        """Verifica se un simbolo esiste (in qualunque scope)"""
        return self.lookup(name) is not None
    
    def exists_in_current_scope(self, name: str) -> bool:
        """Verifica se un simbolo esiste nello scope corrente"""
        return name in self.scopes[self.current_scope_level]
    
    def get_all_symbols(self) -> List[Symbol]:
        """Restituisce tutti i simboli visibili (per debug)"""
        symbols = []
        for scope in self.scopes:
            symbols.extend(scope.values())
        return symbols
    
    def __repr__(self):
        lines = [f"SymbolTable (scope level {self.current_scope_level}):"]
        for level, scope in enumerate(self.scopes):
            lines.append(f"  Scope {level}:")
            for name, symbol in scope.items():
                lines.append(f"    {symbol}")
        return "\n".join(lines)


class TypeChecker:
    """
    Type Checker per DualCode.
    Esegue inferenza e verifica dei tipi sull'AST.
    """
    
    def __init__(self, symbol_table: SymbolTable):
        self.symbol_table = symbol_table
        self.errors: List[str] = []
    
    def check_type_match(self, expected: TypeInfo, actual: TypeInfo,
                        context: str = "") -> bool:
        """
        Verifica se due tipi sono compatibili.
        
        Returns:
            True se compatibili, False altrimenti (aggiunge errore)
        """
        # Exact match
        if expected == actual:
            return True
        
        # Int può essere promosso a float
        if expected.base_type == Type.FLOAT and actual.base_type == Type.INT:
            return True
        
        # Type mismatch
        msg = f"Type mismatch"
        if context:
            msg += f" in {context}"
        msg += f": expected {expected}, got {actual}"
        self.errors.append(msg)
        return False
    
    def has_errors(self) -> bool:
        """Verifica se ci sono errori di tipo"""
        return len(self.errors) > 0
    
    def get_errors(self) -> List[str]:
        """Restituisce tutti gli errori raccolti"""
        return self.errors.copy()
    
    def clear_errors(self):
        """Pulisce gli errori"""
        self.errors.clear()


# ============================================================================
# Environment per Runtime (usato dall'interpreter)
# ============================================================================

class Environment:
    """
    Environment runtime per l'interpreter.
    Simile a SymbolTable ma più semplice, solo per valori runtime.
    """
    
    def __init__(self, parent: Optional['Environment'] = None):
        self.values: Dict[str, Any] = {}
        self.parent = parent
    
    def define(self, name: str, value: Any):
        """Definisce una nuova variabile nell'environment corrente"""
        self.values[name] = value
    
    def get(self, name: str) -> Any:
        """Ottiene il valore di una variabile"""
        if name in self.values:
            return self.values[name]
        if self.parent:
            return self.parent.get(name)
        raise RuntimeError(f"Variabile '{name}' non definita")
    
    def assign(self, name: str, value: Any):
        """Assegna un valore a una variabile esistente"""
        if name in self.values:
            self.values[name] = value
            return
        if self.parent:
            self.parent.assign(name, value)
            return
        raise RuntimeError(f"Variabile '{name}' non definita")
    
    def exists(self, name: str) -> bool:
        """Verifica se una variabile esiste"""
        if name in self.values:
            return True
        if self.parent:
            return self.parent.exists(name)
        return False


# Test
if __name__ == '__main__':
    # Test symbol table
    st = SymbolTable()
    
    # Global scope
    st.declare('x', TypeInfo(Type.INT), 5)
    st.declare('y', TypeInfo(Type.STRING), "hello")
    
    print("Global scope:")
    print(st)
    print()
    
    # Function scope
    st.enter_scope()
    st.declare('local_var', TypeInfo(Type.FLOAT), 3.14)
    
    print("Function scope:")
    print(st)
    print()
    
    # Lookup
    print("Lookup 'x':", st.lookup('x'))
    print("Lookup 'local_var':", st.lookup('local_var'))
    print()
    
    # Exit scope
    st.exit_scope()
    print("Back to global scope:")
    print(st)
    print("Lookup 'local_var' (should be None):", st.lookup('local_var'))
