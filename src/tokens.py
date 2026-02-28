"""
DualCode Token Definitions
Definisce tutti i token supportati dal linguaggio.
"""

from enum import Enum, auto
from dataclasses import dataclass
from typing import Any, Optional


class TokenType(Enum):
    """Tipi di token supportati da DualCode"""
    
    # Literals
    INTEGER = auto()
    FLOAT = auto()
    STRING = auto()
    TRUE = auto()
    FALSE = auto()
    
    # Identifiers
    IDENTIFIER = auto()
    
    # Keywords - Dichiarazioni
    DECLARE = auto()       # declare / dichiara / initialize / inizializza
    
    # Keywords - Tipi
    INT = auto()           # int / intero
    FLOAT_TYPE = auto()    # float / decimale
    STRING_TYPE = auto()   # string / stringa
    BOOLEAN = auto()       # boolean / booleano
    ARRAY = auto()         # array
    
    # Keywords - Controllo flusso
    IF = auto()            # if / se
    THEN = auto()          # then / allora
    ELSE = auto()          # else / altrimenti
    WHILE = auto()         # while / mentre
    DO = auto()            # do / fai
    FOR = auto()           # for / per
    FROM = auto()          # from / da
    TO = auto()            # to / a
    STEP = auto()          # step / passo
    
    # Keywords - Funzioni
    FUNCTION = auto()      # function / funzione
    RETURN = auto()        # return / ritorna
    
    # Keywords - I/O
    SHOW = auto()          # show / mostra
    READ = auto()          # read / leggi
    SYSTEM = auto()        # system / sistema (bash commands)
    BASH = auto()          # bash
    BASH_CODE = auto()     # bash_code (blocco di codice bash puro)
    END_BASH = auto()      # end_bash / fine_bash
    
    # Keywords - Array operations
    APPEND = auto()        # append / aggiungi
    INSERT = auto()        # insert / inserisci
    REMOVE = auto()        # remove / rimuovi
    AT = auto()            # at / alla
    INDEX = auto()         # index / posizione
    IN = auto()            # in
    ELEMENT = auto()       # element / elemento
    FIRST = auto()         # first / primo
    LAST = auto()          # last / ultimo
    OF = auto()            # of / di
    LENGTH = auto()        # length / lunghezza
    SIZE = auto()          # size / dimensione
    ELEMENTS = auto()      # elements / elementi
    HOW = auto()           # how / quanti
    MANY = auto()          # many / molti
    ALL = auto()           # all / tutti
    THE = auto()           # the / gli/le
    LOOP = auto()          # loop / ciclo
    THROUGH = auto()       # through / attraverso / scorri
    SCORRI = auto()        # scorri
    UNTIL = auto()         # until / fino
    EACH = auto()          # each / ogni
    
    # Keywords - Array sum operations
    SUM = auto()           # sum / somma
    
    # Keywords - Operatori logici (come parole)
    AND = auto()           # and / e
    OR = auto()            # or / oppure
    NOT = auto()           # not / non
    
    # Keywords - Comparazioni verbali
    IS = auto()            # is / è
    GREATER = auto()       # greater / maggiore
    LESS = auto()          # less / minore
    THAN = auto()          # than / di
    EQUAL_WORD = auto()    # equal / uguale
    NOTEQUAL_WORD = auto() # not equal / diverso / non uguale
    
    # Operators
    PLUS = auto()          # +
    MINUS = auto()         # -
    MULTIPLY = auto()      # *
    DIVIDE = auto()        # /
    
    EQUAL = auto()         # ==
    NOT_EQUAL = auto()     # !=
    GREATER_EQUAL = auto() # >=
    LESS_EQUAL = auto()    # <=
    GREATER_THAN = auto()  # >
    LESS_THAN = auto()     # <
    
    ASSIGN = auto()        # =
    
    BANG = auto()          # !
    
    # Delimiters
    LPAREN = auto()        # (
    RPAREN = auto()        # )
    LBRACE = auto()        # {
    RBRACE = auto()        # }
    LBRACKET = auto()      # [
    RBRACKET = auto()      # ]
    
    COMMA = auto()         # ,
    COLON = auto()         # :
    SEMICOLON = auto()     # ;
    DOT = auto()           # .
    
    # Special keywords for increment/decrement
    INCREMENT = auto()     # increment / incrementa
    DECREMENT = auto()     # decrement / decrementa
    BY = auto()            # by / di
    
    # End of file
    EOF = auto()
    
    def __str__(self):
        return self.name
    
    def __repr__(self):
        return f"TokenType.{self.name}"


@dataclass
class Token:
    """
    Rappresenta un token del linguaggio.
    
    Attributes:
        type: Il tipo di token
        lexeme: Il testo originale del token
        literal: Il valore letterale (per numeri, stringhe, etc.)
        line: Numero di riga nel codice sorgente (1-indexed)
        column: Numero di colonna nel codice sorgente (1-indexed)
    """
    type: TokenType
    lexeme: str
    literal: Any = None
    line: int = 1
    column: int = 1
    
    def __str__(self):
        if self.literal is not None:
            return f"Token({self.type}, '{self.lexeme}', {self.literal}, {self.line}:{self.column})"
        return f"Token({self.type}, '{self.lexeme}', {self.line}:{self.column})"
    
    def __repr__(self):
        return self.__str__()


# Mappatura keyword bilingue → TokenType
# Il lexer normalizza subito italiano e inglese nello stesso token
KEYWORDS = {
    # Dichiarazioni (IT + EN)
    'declare': TokenType.DECLARE,
    'dichiara': TokenType.DECLARE,
    'initialize': TokenType.DECLARE,
    'inizializza': TokenType.DECLARE,
    
    # Tipi (IT + EN)
    'int': TokenType.INT,
    'intero': TokenType.INT,
    'float': TokenType.FLOAT_TYPE,
    'decimale': TokenType.FLOAT_TYPE,
    'string': TokenType.STRING_TYPE,
    'stringa': TokenType.STRING_TYPE,
    'boolean': TokenType.BOOLEAN,
    'booleano': TokenType.BOOLEAN,
    'array': TokenType.ARRAY,
    
    # Controllo flusso (IT + EN)
    'if': TokenType.IF,
    'se': TokenType.IF,
    'then': TokenType.THEN,
    'allora': TokenType.THEN,
    'else': TokenType.ELSE,
    'altrimenti': TokenType.ELSE,
    'while': TokenType.WHILE,
    'mentre': TokenType.WHILE,
    'do': TokenType.DO,
    'fai': TokenType.DO,
    'for': TokenType.FOR,
    'per': TokenType.FOR,
    'from': TokenType.FROM,
    'da': TokenType.FROM,
    'to': TokenType.TO,
    'a': TokenType.TO,
    'step': TokenType.STEP,
    'passo': TokenType.STEP,
    'loop': TokenType.LOOP,
    'ciclo': TokenType.LOOP,
    'through': TokenType.THROUGH,
    'scorri': TokenType.THROUGH,
    'until': TokenType.UNTIL,
    'fino': TokenType.UNTIL,
    'each': TokenType.EACH,
    'ogni': TokenType.EACH,
    
    # Funzioni (IT + EN)
    'function': TokenType.FUNCTION,
    'funzione': TokenType.FUNCTION,
    'return': TokenType.RETURN,
    'ritorna': TokenType.RETURN,
    
    # I/O (IT + EN)
    'show': TokenType.SHOW,
    'mostra': TokenType.SHOW,
    'print': TokenType.SHOW,
    'stampa': TokenType.SHOW,
    'read': TokenType.READ,
    'leggi': TokenType.READ,
    'system': TokenType.SYSTEM,
    'sistema': TokenType.SYSTEM,
    'bash': TokenType.BASH,
    'bash_code': TokenType.BASH_CODE,
    'codice_bash': TokenType.BASH_CODE,
    'end_bash': TokenType.END_BASH,
    'fine_bash': TokenType.END_BASH,
    
    # Array operations (IT + EN)
    'append': TokenType.APPEND,
    'aggiungi': TokenType.APPEND,
    'insert': TokenType.INSERT,
    'inserisci': TokenType.INSERT,
    'remove': TokenType.REMOVE,
    'rimuovi': TokenType.REMOVE,
    'at': TokenType.AT,
    'alla': TokenType.AT,
    'index': TokenType.INDEX,
    'posizione': TokenType.INDEX,
    'in': TokenType.IN,
    'element': TokenType.ELEMENT,
    'elemento': TokenType.ELEMENT,
    'first': TokenType.FIRST,
    'primo': TokenType.FIRST,
    'last': TokenType.LAST,
    'ultimo': TokenType.LAST,
    'of': TokenType.OF,
    'length': TokenType.LENGTH,
    'lunghezza': TokenType.LENGTH,
    'size': TokenType.SIZE,
    'dimensione': TokenType.SIZE,
    'elements': TokenType.ELEMENTS,
    'elementi': TokenType.ELEMENTS,
    'how': TokenType.HOW,
    'quanti': TokenType.HOW,
    'many': TokenType.MANY,
    'molti': TokenType.MANY,
    'all': TokenType.ALL,
    'tutti': TokenType.ALL,
    'the': TokenType.THE,
    'gli': TokenType.THE,
    'le': TokenType.THE,
    
    # Array sum operations (IT + EN)
    'sum': TokenType.SUM,
    'somma': TokenType.SUM,
    
    # Operatori logici (IT + EN)
    'and': TokenType.AND,
    'e': TokenType.AND,
    'or': TokenType.OR,
    'oppure': TokenType.OR,
    'not': TokenType.NOT,
    'non': TokenType.NOT,
    
    # Comparazioni verbali (IT + EN)
    'is': TokenType.IS,
    'è': TokenType.IS,
    'greater': TokenType.GREATER,
    'maggiore': TokenType.GREATER,
    'less': TokenType.LESS,
    'minore': TokenType.LESS,
    'than': TokenType.THAN,
    'of': TokenType.OF,
    'di': TokenType.OF,  # 'di' can mean both "of" (di array) or "than" (maggiore di)
    'equal': TokenType.EQUAL_WORD,
    'uguale': TokenType.EQUAL_WORD,
    'different': TokenType.NOTEQUAL_WORD,
    'diverso': TokenType.NOTEQUAL_WORD,
    
    # Boolean literals (IT + EN)
    'true': TokenType.TRUE,
    'vero': TokenType.TRUE,
    'false': TokenType.FALSE,
    'falso': TokenType.FALSE,
    
    # Increment/Decrement (IT + EN)
    'increment': TokenType.INCREMENT,
    'incrementa': TokenType.INCREMENT,
    'decrement': TokenType.DECREMENT,
    'decrementa': TokenType.DECREMENT,
    'by': TokenType.BY,
}


def is_keyword(text: str) -> bool:
    """Verifica se una stringa è una keyword del linguaggio"""
    return text.lower() in KEYWORDS


def get_keyword_type(text: str) -> Optional[TokenType]:
    """Restituisce il TokenType per una keyword, o None se non è una keyword"""
    return KEYWORDS.get(text.lower())
