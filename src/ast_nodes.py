"""
DualCode AST (Abstract Syntax Tree) Nodes
Definisce la rappresentazione astratta del programma, indipendente dalla sintassi testuale.
"""

from abc import ABC, abstractmethod
from typing import List, Optional, Any
from enum import Enum, auto
from type_system import Type, TypeInfo


# ============================================================================
# Base Classes
# ============================================================================

class ASTNode(ABC):
    """Classe base per tutti i nodi AST"""
    
    def __init__(self, line: int = 0, column: int = 0):
        self.line = line
        self.column = column
    
    @abstractmethod
    def accept(self, visitor):
        """Pattern Visitor per traversal dell'AST"""
        pass
    
    def __repr__(self):
        return self.__str__()


class Statement(ASTNode):
    """Classe base per tutti gli statement"""
    pass


class Expression(ASTNode):
    """Classe base per tutte le espressioni"""
    
    def __init__(self, line: int = 0, column: int = 0):
        super().__init__(line, column)
        self.type_info: Optional[TypeInfo] = None  # Inferito dal type checker


# ============================================================================
# Program Root
# ============================================================================

class Program(ASTNode):
    """
    Nodo radice dell'AST che contiene tutti gli statement del programma.
    """
    
    def __init__(self, statements: List[Statement]):
        super().__init__()
        self.statements = statements
    
    def accept(self, visitor):
        return visitor.visit_program(self)
    
    def __str__(self):
        return f"Program({len(self.statements)} statements)"


# ============================================================================
# Statements - Dichiarazioni
# ============================================================================

class VariableDeclaration(Statement):
    """
    Dichiarazione di variabile con tipo esplicito.
    
    Esempio: declare int x = 5
    """
    
    def __init__(self, name: str, var_type: Type, 
                 initializer: Optional[Expression] = None,
                 line: int = 0, column: int = 0):
        super().__init__(line, column)
        self.name = name
        self.var_type = var_type
        self.initializer = initializer
    
    def accept(self, visitor):
        return visitor.visit_variable_declaration(self)
    
    def __str__(self):
        init = f" = {self.initializer}" if self.initializer else ""
        return f"VarDecl({self.var_type} {self.name}{init})"


class ArrayDeclaration(Statement):
    """
    Dichiarazione di array.
    
    Esempio: declare array numbers = [1, 2, 3]
    """
    
    def __init__(self, name: str, elements: List[Expression],
                 line: int = 0, column: int = 0):
        super().__init__(line, column)
        self.name = name
        self.elements = elements
    
    def accept(self, visitor):
        return visitor.visit_array_declaration(self)
    
    def __str__(self):
        return f"ArrayDecl({self.name}, {len(self.elements)} elements)"


class Assignment(Statement):
    """
    Assegnazione a una variabile esistente.
    
    Esempio: x = 10
    """
    
    def __init__(self, name: str, value: Expression,
                 line: int = 0, column: int = 0):
        super().__init__(line, column)
        self.name = name
        self.value = value
    
    def accept(self, visitor):
        return visitor.visit_assignment(self)
    
    def __str__(self):
        return f"Assignment({self.name} = {self.value})"


# ============================================================================
# Statements - Controllo Flusso
# ============================================================================

class Block(Statement):
    """
    Blocco di statement racchiuso tra { }
    """
    
    def __init__(self, statements: List[Statement],
                 line: int = 0, column: int = 0):
        super().__init__(line, column)
        self.statements = statements
    
    def accept(self, visitor):
        return visitor.visit_block(self)
    
    def __str__(self):
        return f"Block({len(self.statements)} statements)"


class IfStatement(Statement):
    """
    Statement if-else condizionale.
    
    Esempio:
    if x > 5 then:
    {
        show "ok"
    }
    else:
    {
        show "ko"
    }
    """
    
    def __init__(self, condition: Expression, then_block: Block,
                 else_block: Optional[Block] = None,
                 line: int = 0, column: int = 0):
        super().__init__(line, column)
        self.condition = condition
        self.then_block = then_block
        self.else_block = else_block
    
    def accept(self, visitor):
        return visitor.visit_if_statement(self)
    
    def __str__(self):
        has_else = " + else" if self.else_block else ""
        return f"If({self.condition}){has_else}"


class WhileStatement(Statement):
    """
    Ciclo while.
    
    Esempio:
    while x < 10 do:
    {
        increment x by 1
    }
    """
    
    def __init__(self, condition: Expression, body: Block,
                 line: int = 0, column: int = 0):
        super().__init__(line, column)
        self.condition = condition
        self.body = body
    
    def accept(self, visitor):
        return visitor.visit_while_statement(self)
    
    def __str__(self):
        return f"While({self.condition})"


class ForStatement(Statement):
    """
    Ciclo for con range.
    
    Esempio:
    for i from 0 to 10 step 1:
    {
        show i
    }
    """
    
    def __init__(self, variable: str, start: Expression, end: Expression,
                 step: Optional[Expression] = None, body: Optional[Block] = None,
                 line: int = 0, column: int = 0):
        super().__init__(line, column)
        self.variable = variable
        self.start = start
        self.end = end
        self.step = step  # Default 1 se None
        self.body = body
    
    def accept(self, visitor):
        return visitor.visit_for_statement(self)
    
    def __str__(self):
        step_str = f" step {self.step}" if self.step else ""
        return f"For({self.variable} from {self.start} to {self.end}{step_str})"


class ForEachStatement(Statement):
    """
    Ciclo forEach attraverso un array.
    
    Esempi:
    - loop through array
    - loop through array until position 5
    - scorri array
    - scorri array fino alla posizione 5
    """
    
    def __init__(self, array_name: str, body: Optional[Block] = None,
                 limit: Optional[Expression] = None,
                 line: int = 0, column: int = 0):
        super().__init__(line, column)
        self.array_name = array_name
        self.body = body
        self.limit = limit  # Opzionale: numero massimo di iterazioni
    
    def accept(self, visitor):
        return visitor.visit_for_each_statement(self)
    
    def __str__(self):
        limit_str = f" until {self.limit}" if self.limit else ""
        return f"ForEach(loop through {self.array_name}{limit_str})"


# ============================================================================
# Statements - Funzioni
# ============================================================================

class FunctionDeclaration(Statement):
    """
    Dichiarazione di funzione.
    
    Esempio:
    function sum(a, b):
    {
        return a + b
    }
    """
    
    def __init__(self, name: str, parameters: List[str], body: Block,
                 return_type: Optional[Type] = None,
                 line: int = 0, column: int = 0):
        super().__init__(line, column)
        self.name = name
        self.parameters = parameters
        self.body = body
        self.return_type = return_type  # v0.1: opzionale
    
    def accept(self, visitor):
        return visitor.visit_function_declaration(self)
    
    def __str__(self):
        params = ", ".join(self.parameters)
        return f"FunctionDecl({self.name}({params}))"


class ReturnStatement(Statement):
    """
    Statement return.
    
    Esempio: return x + 5
    """
    
    def __init__(self, value: Optional[Expression] = None,
                 line: int = 0, column: int = 0):
        super().__init__(line, column)
        self.value = value
    
    def accept(self, visitor):
        return visitor.visit_return_statement(self)
    
    def __str__(self):
        val = f" {self.value}" if self.value else ""
        return f"Return{val}"


# ============================================================================
# Statements - I/O
# ============================================================================

class PrintStatement(Statement):
    """
    Statement per output.
    
    Esempio: show "Hello World"
    """
    
    def __init__(self, expression: Expression,
                 line: int = 0, column: int = 0):
        super().__init__(line, column)
        self.expression = expression
    
    def accept(self, visitor):
        return visitor.visit_print_statement(self)
    
    def __str__(self):
        return f"Print({self.expression})"


class InputStatement(Statement):
    """
    Statement per input.
    
    Esempio: read name
    """
    
    def __init__(self, variable_name: str,
                 line: int = 0, column: int = 0):
        super().__init__(line, column)
        self.variable_name = variable_name
    
    def accept(self, visitor):
        return visitor.visit_input_statement(self)
    
    def __str__(self):
        return f"Read({self.variable_name})"


class SystemCommandStatement(Statement):
    """
    Statement per eseguire comandi bash/sistema.
    
    Esempi:
    - system "ls -la"
    - sistema "mkdir folder"
    - bash "cat file.txt"
    """
    
    def __init__(self, command: str,
                 line: int = 0, column: int = 0):
        super().__init__(line, column)
        self.command = command
    
    def accept(self, visitor):
        return visitor.visit_system_command(self)
    
    def __str__(self):
        return f"System({self.command})"


class BashBlockStatement(Statement):
    """
    Statement per blocchi di codice bash puro.
    
    Esempi:
    bash:
    {
        if [ "$nome" == "Mario" ]; then
            echo "è mario"
        fi
    }
    """
    
    def __init__(self, code: str,
                 line: int = 0, column: int = 0):
        super().__init__(line, column)
        self.code = code
    
    def accept(self, visitor):
        return visitor.visit_bash_block(self)
    
    def __str__(self):
        return f"BashBlock({self.code[:30]}...)"


# ============================================================================
# Statements - Array Operations
# ============================================================================

class ArrayOpType(Enum):
    """Tipi di operazioni su array"""
    APPEND = auto()
    INSERT = auto()
    REMOVE = auto()


class ArrayOperation(Statement):
    """
    Operazioni su array (append, insert, remove).
    
    Esempi:
    - append 5 to numbers
    - insert 10 at index 2 in numbers
    - remove element at 3 from numbers
    """
    
    def __init__(self, op_type: ArrayOpType, array_name: str,
                 value: Optional[Expression] = None,
                 index: Optional[Expression] = None,
                 line: int = 0, column: int = 0):
        super().__init__(line, column)
        self.op_type = op_type
        self.array_name = array_name
        self.value = value
        self.index = index
    
    def accept(self, visitor):
        return visitor.visit_array_operation(self)
    
    def __str__(self):
        return f"ArrayOp({self.op_type.name}, {self.array_name})"


# ============================================================================
# Statements - Expression Statement
# ============================================================================

class ExpressionStatement(Statement):
    """
    Statement che consiste di una singola espressione.
    Usato per function calls che non vengono usati come valori.
    """
    
    def __init__(self, expression: Expression,
                 line: int = 0, column: int = 0):
        super().__init__(line, column)
        self.expression = expression
    
    def accept(self, visitor):
        return visitor.visit_expression_statement(self)
    
    def __str__(self):
        return f"ExprStmt({self.expression})"


# ============================================================================
# Expressions - Binary e Unary
# ============================================================================

class BinaryOperator(Enum):
    """Operatori binari supportati"""
    # Aritmetici
    ADD = auto()
    SUBTRACT = auto()
    MULTIPLY = auto()
    DIVIDE = auto()
    
    # Confronto
    GREATER = auto()
    LESS = auto()
    GREATER_EQUAL = auto()
    LESS_EQUAL = auto()
    EQUAL = auto()
    NOT_EQUAL = auto()
    
    # Logici
    AND = auto()
    OR = auto()
    
    def __str__(self):
        symbols = {
            BinaryOperator.ADD: '+',
            BinaryOperator.SUBTRACT: '-',
            BinaryOperator.MULTIPLY: '*',
            BinaryOperator.DIVIDE: '/',
            BinaryOperator.GREATER: '>',
            BinaryOperator.LESS: '<',
            BinaryOperator.GREATER_EQUAL: '>=',
            BinaryOperator.LESS_EQUAL: '<=',
            BinaryOperator.EQUAL: '==',
            BinaryOperator.NOT_EQUAL: '!=',
            BinaryOperator.AND: 'and',
            BinaryOperator.OR: 'or',
        }
        return symbols.get(self, self.name)


class BinaryExpression(Expression):
    """
    Espressione binaria (left op right).
    
    Esempio: x + 5, a > b, x and y
    """
    
    def __init__(self, left: Expression, operator: BinaryOperator,
                 right: Expression, line: int = 0, column: int = 0):
        super().__init__(line, column)
        self.left = left
        self.operator = operator
        self.right = right
    
    def accept(self, visitor):
        return visitor.visit_binary_expression(self)
    
    def __str__(self):
        return f"({self.left} {self.operator} {self.right})"


class UnaryOperator(Enum):
    """Operatori unari supportati"""
    NEGATE = auto()  # -
    NOT = auto()     # !
    
    def __str__(self):
        return '-' if self == UnaryOperator.NEGATE else '!'


class UnaryExpression(Expression):
    """
    Espressione unaria (op operand).
    
    Esempio: -x, !flag
    """
    
    def __init__(self, operator: UnaryOperator, operand: Expression,
                 line: int = 0, column: int = 0):
        super().__init__(line, column)
        self.operator = operator
        self.operand = operand
    
    def accept(self, visitor):
        return visitor.visit_unary_expression(self)
    
    def __str__(self):
        return f"{self.operator}{self.operand}"


# ============================================================================
# Expressions - Literals e References
# ============================================================================

class Literal(Expression):
    """
    Valore letterale (numero, stringa, boolean).
    
    Esempi: 42, 3.14, "hello", true
    """
    
    def __init__(self, value: Any, value_type: Type,
                 line: int = 0, column: int = 0):
        super().__init__(line, column)
        self.value = value
        self.value_type = value_type
        self.type_info = TypeInfo(value_type)
    
    def accept(self, visitor):
        return visitor.visit_literal(self)
    
    def __str__(self):
        if self.value_type == Type.STRING:
            return f'"{self.value}"'
        return str(self.value)


class VariableReference(Expression):
    """
    Riferimento a una variabile.
    
    Esempio: x, name, counter
    """
    
    def __init__(self, name: str, line: int = 0, column: int = 0):
        super().__init__(line, column)
        self.name = name
    
    def accept(self, visitor):
        return visitor.visit_variable_reference(self)
    
    def __str__(self):
        return self.name


# ============================================================================
# Expressions - Function Call e Array Access
# ============================================================================

class FunctionCall(Expression):
    """
    Chiamata di funzione.
    
    Esempio: sum(5, 3), print("hello")
    """
    
    def __init__(self, name: str, arguments: List[Expression],
                 line: int = 0, column: int = 0):
        super().__init__(line, column)
        self.name = name
        self.arguments = arguments
    
    def accept(self, visitor):
        return visitor.visit_function_call(self)
    
    def __str__(self):
        args = ", ".join(str(arg) for arg in self.arguments)
        return f"{self.name}({args})"


class ArrayAccess(Expression):
    """
    Accesso a elemento di array.
    
    Esempio: numbers[5], arr[i]
    """
    
    def __init__(self, array_name: str, index: Expression,
                 line: int = 0, column: int = 0):
        super().__init__(line, column)
        self.array_name = array_name
        self.index = index
    
    def accept(self, visitor):
        return visitor.visit_array_access(self)
    
    def __str__(self):
        return f"{self.array_name}[{self.index}]"


class ArrayElementAccess(Expression):
    """
    Accesso a primo/ultimo elemento di array con sintassi verbale.
    
    Esempi:
    - first element of numbers
    - last element of numbers
    - primo elemento di array
    - ultimo elemento di array
    """
    
    def __init__(self, position: str, array_name: str,
                 line: int = 0, column: int = 0):
        super().__init__(line, column)
        self.position = position  # "first" o "last"
        self.array_name = array_name
    
    def accept(self, visitor):
        return visitor.visit_array_element_access(self)
    
    def __str__(self):
        return f"{self.position} element of {self.array_name}"


class ArrayLengthAccess(Expression):
    """
    Accesso alla lunghezza di un array.
    
    Esempi:
    - length of array
    - size of numbers
    - lunghezza di array
    - quanti elementi di array
    """
    
    def __init__(self, array_name: str,
                 line: int = 0, column: int = 0):
        super().__init__(line, column)
        self.array_name = array_name
    
    def accept(self, visitor):
        return visitor.visit_array_length_access(self)
    
    def __str__(self):
        return f"length of {self.array_name}"


# ============================================================================
# Expressions - Array Sum
# ============================================================================

class ArraySum(Expression):
    """
    Somma elementi di un array.
    
    Esempi:
    - sum elements of numbers
    - somma elementi di numeri
    - sum element 0 and element 2 of numbers
    - somma elemento 0 e elemento 2 di numeri
    
    Se indices è None, somma tutti gli elementi.
    Se indices è una lista, somma solo gli elementi agli indici specificati.
    
    Può essere usato in:
    - show somma elementi di array
    - declare int x = sum elements of array
    """
    
    def __init__(self, array_name: str, 
                 indices: Optional[list] = None,
                 line: int = 0, column: int = 0):
        super().__init__(line, column)
        self.array_name = array_name
        self.indices = indices  # None = all elements, or list of Expression
    
    def accept(self, visitor):
        return visitor.visit_array_sum(self)
    
    def __str__(self):
        if self.indices is None:
            return f"sum(all elements of {self.array_name})"
        return f"sum({len(self.indices)} specific elements of {self.array_name})"


# ============================================================================
# Visitor Pattern Base
# ============================================================================

class ASTVisitor(ABC):
    """
    Interfaccia base per visitor dell'AST.
    Usato per traversal, type checking, interpretation, etc.
    """
    
    @abstractmethod
    def visit_program(self, node: Program): pass
    
    @abstractmethod
    def visit_variable_declaration(self, node: VariableDeclaration): pass
    
    @abstractmethod
    def visit_array_declaration(self, node: ArrayDeclaration): pass
    
    @abstractmethod
    def visit_assignment(self, node: Assignment): pass
    
    @abstractmethod
    def visit_block(self, node: Block): pass
    
    @abstractmethod
    def visit_if_statement(self, node: IfStatement): pass
    
    @abstractmethod
    def visit_while_statement(self, node: WhileStatement): pass
    
    @abstractmethod
    def visit_for_statement(self, node: ForStatement): pass
    
    @abstractmethod
    def visit_function_declaration(self, node: FunctionDeclaration): pass
    
    @abstractmethod
    def visit_return_statement(self, node: ReturnStatement): pass
    
    @abstractmethod
    def visit_print_statement(self, node: PrintStatement): pass
    
    @abstractmethod
    def visit_input_statement(self, node: InputStatement): pass
    
    @abstractmethod
    def visit_array_operation(self, node: ArrayOperation): pass
    
    @abstractmethod
    def visit_expression_statement(self, node: ExpressionStatement): pass
    
    @abstractmethod
    def visit_binary_expression(self, node: BinaryExpression): pass
    
    @abstractmethod
    def visit_unary_expression(self, node: UnaryExpression): pass
    
    @abstractmethod
    def visit_literal(self, node: Literal): pass
    
    @abstractmethod
    def visit_variable_reference(self, node: VariableReference): pass
    
    @abstractmethod
    def visit_function_call(self, node: FunctionCall): pass
    
    @abstractmethod
    def visit_array_access(self, node: ArrayAccess): pass
    
    @abstractmethod
    def visit_array_element_access(self, node: 'ArrayElementAccess'): pass
    
    @abstractmethod
    def visit_array_length_access(self, node: 'ArrayLengthAccess'): pass
    
    @abstractmethod
    def visit_array_sum(self, node: 'ArraySum'): pass
