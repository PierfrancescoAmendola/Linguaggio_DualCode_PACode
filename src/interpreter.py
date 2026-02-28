"""
DualCode Interpreter
Esegue l'AST usando il pattern Visitor.
"""

from typing import Any, List, Dict, Optional
from ast_nodes import *
from symbol_table import Environment
from type_system import Type, TypeInfo


class ReturnException(Exception):
    """Eccezione usata per implementare il return nelle funzioni"""
    def __init__(self, value: Any):
        self.value = value


class RuntimeError(Exception):
    """Eccezione per errori runtime"""
    pass


class DualCodeFunction:
    """Rappresenta una funzione DualCode callable"""
    def __init__(self, declaration: FunctionDeclaration, closure: Environment):
        self.declaration = declaration
        self.closure = closure  # Environment di chiusura (per closure support)
    
    def call(self, interpreter: 'Interpreter', arguments: List[Any]) -> Any:
        """Esegue la funzione con gli argomenti forniti"""
        # Crea nuovo environment per la funzione
        environment = Environment(self.closure)
        
        # Bind dei parametri
        for i, param in enumerate(self.declaration.parameters):
            environment.define(param, arguments[i])
        
        # Esegui il body della funzione
        try:
            interpreter.execute_block(self.declaration.body.statements, environment)
        except ReturnException as ret:
            return ret.value
        
        # Se non c'è return esplicito, restituisce None
        return None
    
    def arity(self) -> int:
        """Numero di parametri"""
        return len(self.declaration.parameters)
    
    def __str__(self):
        return f"<function {self.declaration.name}>"


class Interpreter(ASTVisitor):
    """
    Interpreter per DualCode.
    Esegue l'AST usando il pattern Visitor.
    """
    
    def __init__(self):
        self.globals = Environment()  # Global environment
        self.environment = self.globals  # Current environment
        self.output: List[str] = []  # Output buffer per testing
    
    def interpret(self, program: Program):
        """Interpreta un programma completo"""
        try:
            return self.visit_program(program)
        except RuntimeError as e:
            print(f"Runtime Error: {e}")
            raise
        except Exception as e:
            print(f"Interpreter Error: {e}")
            raise
    
    def execute_block(self, statements: List[Statement], environment: Environment):
        """Esegue un blocco di statement in un nuovo environment"""
        previous = self.environment
        try:
            self.environment = environment
            
            for statement in statements:
                statement.accept(self)
        finally:
            self.environment = previous
    
    # ========================================================================
    # Program
    # ========================================================================
    
    def visit_program(self, node: Program):
        """Esegue tutti gli statement del programma"""
        for statement in node.statements:
            statement.accept(self)
    
    # ========================================================================
    # Declarations
    # ========================================================================
    
    def visit_variable_declaration(self, node: VariableDeclaration):
        """Dichiara una variabile con valore iniziale"""
        value = None
        if node.initializer:
            value = node.initializer.accept(self)
        
        self.environment.define(node.name, value)
    
    def visit_array_declaration(self, node: ArrayDeclaration):
        """Dichiara un array"""
        elements = [expr.accept(self) for expr in node.elements]
        self.environment.define(node.name, elements)
    
    def visit_assignment(self, node: Assignment):
        """Assegna un valore a una variabile esistente"""
        value = node.value.accept(self)
        self.environment.assign(node.name, value)
    
    # ========================================================================
    # Control Flow
    # ========================================================================
    
    def visit_block(self, node: Block):
        """Esegue un blocco creando un nuovo scope"""
        self.execute_block(node.statements, Environment(self.environment))
    
    def visit_if_statement(self, node: IfStatement):
        """Esegue un if-else statement"""
        condition = node.condition.accept(self)
        
        if self.is_truthy(condition):
            node.then_block.accept(self)
        elif node.else_block:
            node.else_block.accept(self)
    
    def visit_while_statement(self, node: WhileStatement):
        """Esegue un while loop"""
        while self.is_truthy(node.condition.accept(self)):
            node.body.accept(self)
    
    def visit_for_statement(self, node: ForStatement):
        """Esegue un for loop"""
        # Valuta start, end, step
        start = node.start.accept(self)
        end = node.end.accept(self)
        step = node.step.accept(self) if node.step else 1
        
        # Verifica che siano numeri
        if not isinstance(start, (int, float)):
            raise RuntimeError(f"For loop start deve essere un numero, ricevuto {type(start)}")
        if not isinstance(end, (int, float)):
            raise RuntimeError(f"For loop end deve essere un numero, ricevuto {type(end)}")
        if not isinstance(step, (int, float)):
            raise RuntimeError(f"For loop step deve essere un numero, ricevuto {type(step)}")
        
        # Crea nuovo scope per la variabile loop
        loop_env = Environment(self.environment)
        previous = self.environment
        
        try:
            self.environment = loop_env
            
            # Loop (esclude il valore finale, come Python's range)
            current = start
            if step > 0:
                while current < end:
                    loop_env.define(node.variable, current)
                    if node.body:
                        node.body.accept(self)
                    current += step
            else:
                while current > end:
                    loop_env.define(node.variable, current)
                    if node.body:
                        node.body.accept(self)
                    current += step
        finally:
            self.environment = previous
    
    def visit_for_each_statement(self, node: ForEachStatement):
        """Esegue un for_each loop attraverso un array"""
        # Ottieni l'array
        array = self.environment.get(node.array_name)
        
        if not isinstance(array, list):
            raise RuntimeError(f"'{node.array_name}' non è un array")
        
        # Determina il limite
        max_iterations = len(array)
        if node.limit:
            limit_value = node.limit.accept(self)
            if not isinstance(limit_value, int):
                raise RuntimeError(f"Limit deve essere un intero")
            max_iterations = min(max_iterations, limit_value)
        
        # Esegui il ciclo con accesso all'elemento corrente
        previous_env = self.environment
        try:
            for element in array[:max_iterations]:
                # Crea un nuovo scope per ogni iterazione
                loop_env = Environment(previous_env)
                # Rendi disponibile l'elemento corrente con nomi diversi
                loop_env.define("current", element)
                loop_env.define("elemento_corrente", element)
                loop_env.define("item", element)
                
                # Ora usa il nuovo ambiente
                self.environment = loop_env
                if node.body:
                    node.body.accept(self)
        finally:
            self.environment = previous_env
    
    # ========================================================================
    # Functions
    # ========================================================================
    
    def visit_function_declaration(self, node: FunctionDeclaration):
        """Dichiara una funzione"""
        function = DualCodeFunction(node, self.environment)
        self.environment.define(node.name, function)
    
    def visit_return_statement(self, node: ReturnStatement):
        """Esegue un return"""
        value = None
        if node.value:
            value = node.value.accept(self)
        
        raise ReturnException(value)
    
    # ========================================================================
    # I/O
    # ========================================================================
    
    def visit_print_statement(self, node: PrintStatement):
        """Stampa un valore"""
        value = node.expression.accept(self)
        output = self.stringify(value)
        print(output)
        self.output.append(output)  # Per testing
    
    def visit_input_statement(self, node: InputStatement):
        """Legge input dall'utente"""
        value = input().strip()  # Trimma whitespace
        
        # Prova a inferire il tipo
        # 1. Prova int
        try:
            value = int(value)
        except ValueError:
            # 2. Prova float
            try:
                value = float(value)
            except ValueError:
                # 3. Rimane string
                pass
        
        self.environment.assign(node.variable_name, value)
    
    def visit_system_command(self, node):
        """Esegue un comando bash/sistema"""
        import subprocess
        
        try:
            # Esegui il comando bash
            result = subprocess.run(
                node.command,
                shell=True,
                capture_output=True,
                text=True,
                timeout=30
            )
            
            # Se il comando ha output, stampalo
            if result.stdout:
                print(result.stdout, end='')
            
            # Se c'è un errore, stampalo anche
            if result.stderr:
                print(result.stderr, end='', file=__import__('sys').stderr)
            
            # Ritorna il codice di uscita
            return result.returncode
            
        except subprocess.TimeoutExpired:
            raise RuntimeError(f"Command timeout: {node.command}")
        except Exception as e:
            raise RuntimeError(f"System command error: {str(e)}")
    
    def visit_bash_block(self, node):
        """Esegue un blocco di codice bash puro in modo interattivo"""
        import subprocess
        import sys
        
        try:
            # Esegui il codice bash in modo INTERATTIVO (senza catturare output/input)
            # Così stdin/stdout/stderr passano direttamente al terminale
            result = subprocess.run(
                node.code,
                shell=True,
                stdin=sys.stdin,        # Passa stdin diretto (per read interattivo)
                stdout=sys.stdout,      # Passa stdout diretto (per output immediato)
                stderr=sys.stderr,      # Passa stderr diretto
                timeout=60              # 60 secondi di timeout
            )
            
            # Ritorna il codice di uscita
            return result.returncode
            
        except subprocess.TimeoutExpired:
            raise RuntimeError(f"Bash block timeout (>60s)")
        except Exception as e:
            raise RuntimeError(f"Bash block error: {str(e)}")
    
    # ========================================================================
    # Array Operations
    # ========================================================================
    
    def visit_array_operation(self, node: ArrayOperation):
        """Esegue operazioni su array"""
        array = self.environment.get(node.array_name)
        
        if not isinstance(array, list):
            raise RuntimeError(f"'{node.array_name}' non è un array")
        
        if node.op_type == ArrayOpType.APPEND:
            value = node.value.accept(self)
            array.append(value)
        
        elif node.op_type == ArrayOpType.INSERT:
            value = node.value.accept(self)
            index = node.index.accept(self)
            
            if not isinstance(index, int):
                raise RuntimeError(f"Index deve essere un intero, ricevuto {type(index)}")
            
            array.insert(index, value)
        
        elif node.op_type == ArrayOpType.REMOVE:
            index = node.index.accept(self)
            
            if not isinstance(index, int):
                raise RuntimeError(f"Index deve essere un intero, ricevuto {type(index)}")
            
            if 0 <= index < len(array):
                array.pop(index)
            else:
                raise RuntimeError(f"Index {index} fuori range per array di lunghezza {len(array)}")
    
    # ========================================================================
    # Expression Statement
    # ========================================================================
    
    def visit_expression_statement(self, node: ExpressionStatement):
        """Valuta un'espressione (es: function call)"""
        node.expression.accept(self)
    
    # ========================================================================
    # Expressions - Binary e Unary
    # ========================================================================
    
    def visit_binary_expression(self, node: BinaryExpression) -> Any:
        """Valuta un'espressione binaria"""
        left = node.left.accept(self)
        right = node.right.accept(self)
        
        op = node.operator
        
        # Arithmetic
        if op == BinaryOperator.ADD:
            if isinstance(left, str) or isinstance(right, str):
                # String concatenation
                return str(left) + str(right)
            return left + right
        
        if op == BinaryOperator.SUBTRACT:
            return left - right
        
        if op == BinaryOperator.MULTIPLY:
            return left * right
        
        if op == BinaryOperator.DIVIDE:
            if right == 0:
                raise RuntimeError("Divisione per zero")
            return left / right
        
        # Comparison
        if op == BinaryOperator.GREATER:
            return left > right
        
        if op == BinaryOperator.LESS:
            return left < right
        
        if op == BinaryOperator.GREATER_EQUAL:
            return left >= right
        
        if op == BinaryOperator.LESS_EQUAL:
            return left <= right
        
        if op == BinaryOperator.EQUAL:
            return left == right
        
        if op == BinaryOperator.NOT_EQUAL:
            return left != right
        
        # Logical
        if op == BinaryOperator.AND:
            return self.is_truthy(left) and self.is_truthy(right)
        
        if op == BinaryOperator.OR:
            return self.is_truthy(left) or self.is_truthy(right)
        
        raise RuntimeError(f"Operatore binario sconosciuto: {op}")
    
    def visit_unary_expression(self, node: UnaryExpression) -> Any:
        """Valuta un'espressione unaria"""
        operand = node.operand.accept(self)
        
        if node.operator == UnaryOperator.NEGATE:
            return -operand
        
        if node.operator == UnaryOperator.NOT:
            return not self.is_truthy(operand)
        
        raise RuntimeError(f"Operatore unario sconosciuto: {node.operator}")
    
    # ========================================================================
    # Expressions - Literals e References
    # ========================================================================
    
    def visit_literal(self, node: Literal) -> Any:
        """Restituisce il valore letterale"""
        return node.value
    
    def visit_variable_reference(self, node: VariableReference) -> Any:
        """Restituisce il valore di una variabile"""
        return self.environment.get(node.name)
    
    # ========================================================================
    # Expressions - Function Call e Array Access
    # ========================================================================
    
    def visit_function_call(self, node: FunctionCall) -> Any:
        """Chiama una funzione"""
        callee = self.environment.get(node.name)
        
        if not isinstance(callee, DualCodeFunction):
            raise RuntimeError(f"'{node.name}' non è una funzione")
        
        # Valuta gli argomenti
        arguments = [arg.accept(self) for arg in node.arguments]
        
        # Verifica arity
        if len(arguments) != callee.arity():
            raise RuntimeError(
                f"Funzione '{node.name}' richiede {callee.arity()} argomenti, "
                f"ricevuti {len(arguments)}"
            )
        
        return callee.call(self, arguments)
    
    def visit_array_access(self, node: ArrayAccess) -> Any:
        """Accede a un elemento di array"""
        array = self.environment.get(node.array_name)
        
        if not isinstance(array, list):
            raise RuntimeError(f"'{node.array_name}' non è un array")
        
        index = node.index.accept(self)
        
        if not isinstance(index, int):
            raise RuntimeError(f"Index deve essere un intero, ricevuto {type(index)}")
        
        if 0 <= index < len(array):
            return array[index]
        else:
            raise RuntimeError(
                f"Index {index} fuori range per array di lunghezza {len(array)}"
            )
    
    def visit_array_element_access(self, node) -> Any:
        """Accede al primo o ultimo elemento di un array"""
        array = self.environment.get(node.array_name)
        
        if not isinstance(array, list):
            raise RuntimeError(f"'{node.array_name}' non è un array")
        
        if len(array) == 0:
            raise RuntimeError(f"Array '{node.array_name}' è vuoto")
        
        if node.position == "first":
            return array[0]
        elif node.position == "last":
            return array[-1]
        else:
            raise RuntimeError(f"Posizione sconosciuta: {node.position}")
    
    def visit_array_length_access(self, node) -> int:
        """Ritorna la lunghezza di un array"""
        array = self.environment.get(node.array_name)
        
        if not isinstance(array, list):
            raise RuntimeError(f"'{node.array_name}' non è un array")
        
        return len(array)
    
    def visit_array_sum(self, node) -> float:
        """
        Somma elementi di un array.
        Supporta:
        - sum elements of array → somma tutti gli elementi
        - sum element 0 and element 2 of array → somma elementi specifici
        """
        array = self.environment.get(node.array_name)
        
        if not isinstance(array, list):
            raise RuntimeError(f"'{node.array_name}' non è un array")
        
        if node.indices is None:
            # Somma tutti gli elementi
            total = 0
            for elem in array:
                if isinstance(elem, (int, float)):
                    total += elem
                else:
                    raise RuntimeError(f"Non posso sommare elemento di tipo {type(elem).__name__}: {elem}")
            return total
        else:
            # Somma solo elementi specifici
            total = 0
            for idx_expr in node.indices:
                idx = idx_expr.accept(self)
                
                if not isinstance(idx, int):
                    raise RuntimeError(f"Index deve essere un intero, ricevuto {type(idx)}")
                
                if idx < 0 or idx >= len(array):
                    raise RuntimeError(f"Index {idx} fuori range per array di lunghezza {len(array)}")
                
                elem = array[idx]
                if isinstance(elem, (int, float)):
                    total += elem
                else:
                    raise RuntimeError(f"Non posso sommare elemento di tipo {type(elem).__name__}: {elem}")
            
            return total
    
    # ========================================================================
    # Utility methods
    # ========================================================================
    
    def is_truthy(self, value: Any) -> bool:
        """
        Determina la truthiness di un valore.
        
        - None/False → False
        - 0 → False
        - "" → False
        - [] → False
        - Tutto il resto → True
        """
        if value is None or value is False:
            return False
        if isinstance(value, (int, float)) and value == 0:
            return False
        if isinstance(value, str) and value == "":
            return False
        if isinstance(value, list) and len(value) == 0:
            return False
        return True
    
    def stringify(self, value: Any) -> str:
        """Converte un valore in stringa per output"""
        if value is None:
            return "null"
        
        if isinstance(value, bool):
            return "true" if value else "false"
        
        if isinstance(value, float):
            # Rimuovi .0 da float interi
            if value == int(value):
                return str(int(value))
            return str(value)
        
        if isinstance(value, list):
            elements = [self.stringify(elem) for elem in value]
            return "[" + ", ".join(elements) + "]"
        
        return str(value)
    
    def get_output(self) -> List[str]:
        """Restituisce l'output buffer (per testing)"""
        return self.output.copy()
    
    def clear_output(self):
        """Pulisce l'output buffer"""
        self.output.clear()


# ============================================================================
# Utility Functions
# ============================================================================

def run(source: str):
    """
    Esegue codice DualCode da stringa.
    
    Args:
        source: Codice sorgente DualCode
    """
    from lexer import tokenize
    from parser import parse
    
    # Lexer
    tokens = tokenize(source)
    
    # Parser
    ast = parse(tokens)
    
    # Interpreter
    interpreter = Interpreter()
    interpreter.interpret(ast)


if __name__ == '__main__':
    # Test interpreter
    test_code = '''
    declare int x = 10
    declare int y = 20
    
    if x is less than y then:
    {
        show "x è minore di y"
    }
    else:
    {
        show "x è maggiore o uguale a y"
    }
    
    declare array numbers = [1, 2, 3, 4, 5]
    show numbers
    
    function sum(a, b):
    {
        return a + b
    }
    
    declare int result = sum(x, y)
    show result
    '''
    
    print("=== Esecuzione Test ===")
    run(test_code)
