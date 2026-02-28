"""
DualCode Type System
Definisce i tipi supportati dal linguaggio e le operazioni di type checking.
"""

from enum import Enum, auto
from typing import Union, List, Optional


class Type(Enum):
    """Tipi primitivi supportati da DualCode"""
    INT = auto()
    FLOAT = auto()
    STRING = auto()
    BOOLEAN = auto()
    ARRAY = auto()
    VOID = auto()
    FUNCTION = auto()
    ANY = auto()  # tipo generico per parametri non tipizzati
    
    def __str__(self):
        return self.name.lower()
    
    def __repr__(self):
        return f"Type.{self.name}"


class TypeInfo:
    """
    Informazioni complete su un tipo, incluso array element type
    e function signature
    """
    def __init__(self, base_type: Type, element_type: Optional['TypeInfo'] = None):
        self.base_type = base_type
        self.element_type = element_type  # Per array
        
    def __str__(self):
        if self.base_type == Type.ARRAY and self.element_type:
            return f"array<{self.element_type}>"
        return str(self.base_type)
    
    def __eq__(self, other):
        if not isinstance(other, TypeInfo):
            return False
        if self.base_type != other.base_type:
            return False
        if self.base_type == Type.ARRAY:
            return self.element_type == other.element_type
        return True
    
    def __hash__(self):
        return hash((self.base_type, self.element_type))


class TypeError(Exception):
    """Eccezione per errori di tipo"""
    pass


def check_type_compatibility(expected: TypeInfo, actual: TypeInfo, 
                             operation: str = "") -> bool:
    """
    Verifica compatibilità tra tipi.
    Supporta conversioni implicite limitate (int -> float)
    """
    if expected == actual:
        return True
    
    # Int può essere promosso a float
    if expected.base_type == Type.FLOAT and actual.base_type == Type.INT:
        return True
    
    return False


def infer_binary_op_type(left: TypeInfo, right: TypeInfo, 
                         operator: str) -> TypeInfo:
    """
    Inferisce il tipo risultante da un'operazione binaria.
    
    Regole:
    - Operazioni aritmetiche: int + int = int, float + float = float, int + float = float
    - Operazioni logiche/confronto: sempre boolean
    - String concatenation: string + string = string
    """
    arithmetic_ops = {'+', '-', '*', '/'}
    comparison_ops = {'>', '<', '>=', '<=', '==', '!='}
    logical_ops = {'and', 'or'}
    
    # Operazioni logiche e confronto → boolean
    if operator in comparison_ops or operator in logical_ops:
        return TypeInfo(Type.BOOLEAN)
    
    # Operazioni aritmetiche
    if operator in arithmetic_ops:
        # String concatenation
        if operator == '+' and left.base_type == Type.STRING and right.base_type == Type.STRING:
            return TypeInfo(Type.STRING)
        
        # Numeric operations
        if left.base_type in (Type.INT, Type.FLOAT) and right.base_type in (Type.INT, Type.FLOAT):
            # Se uno è float, il risultato è float
            if left.base_type == Type.FLOAT or right.base_type == Type.FLOAT:
                return TypeInfo(Type.FLOAT)
            return TypeInfo(Type.INT)
        
        raise TypeError(
            f"Operazione '{operator}' non supportata tra {left} e {right}"
        )
    
    raise TypeError(f"Operatore '{operator}' non riconosciuto")


def infer_unary_op_type(operand: TypeInfo, operator: str) -> TypeInfo:
    """
    Inferisce il tipo risultante da un'operazione unaria.
    
    - '-' richiede int o float → stesso tipo
    - '!' richiede boolean → boolean
    """
    if operator == '-':
        if operand.base_type in (Type.INT, Type.FLOAT):
            return operand
        raise TypeError(f"Operatore '-' non applicabile a tipo {operand}")
    
    if operator == '!':
        if operand.base_type == Type.BOOLEAN:
            return TypeInfo(Type.BOOLEAN)
        raise TypeError(f"Operatore '!' richiede boolean, ricevuto {operand}")
    
    raise TypeError(f"Operatore unario '{operator}' non riconosciuto")


# Mappatura da keyword a Type
KEYWORD_TO_TYPE = {
    'int': Type.INT,
    'intero': Type.INT,
    'float': Type.FLOAT,
    'decimale': Type.FLOAT,
    'string': Type.STRING,
    'stringa': Type.STRING,
    'boolean': Type.BOOLEAN,
    'booleano': Type.BOOLEAN,
    'array': Type.ARRAY,
}


def keyword_to_type(keyword: str) -> Type:
    """Converte una keyword di tipo in Type enum"""
    type_val = KEYWORD_TO_TYPE.get(keyword.lower())
    if type_val is None:
        raise ValueError(f"Tipo '{keyword}' non riconosciuto")
    return type_val


def type_to_python(value, type_info: TypeInfo):
    """
    Converte un valore DualCode nel corrispondente tipo Python
    per l'esecuzione nell'interpreter
    """
    if type_info.base_type == Type.INT:
        return int(value)
    elif type_info.base_type == Type.FLOAT:
        return float(value)
    elif type_info.base_type == Type.STRING:
        return str(value)
    elif type_info.base_type == Type.BOOLEAN:
        return bool(value)
    elif type_info.base_type == Type.ARRAY:
        return list(value)
    return value
