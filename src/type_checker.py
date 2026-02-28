"""
DualCode Type Checker
Type checking statico preliminare sulla AST.
Basato sulla semantica formale definita in FORMAL_SEMANTICS.md
"""

from typing import Dict, List, Optional, Tuple
from ast_nodes import *
from type_system import Type, TypeInfo
from dataclasses import dataclass


@dataclass
class TypeCheckError:
    """Errore di type checking"""
    message: str
    line: int = 0
    column: int = 0
    
    def __str__(self):
        if self.line > 0:
            return f"TypeError at line {self.line}, column {self.column}: {self.message}"
        return f"TypeError: {self.message}"


class TypeEnvironment:
    """
    Ambiente di tipi per DualCode.
    Γ : Identifier ⇀ Type
    """
    
    def __init__(self, parent: Optional['TypeEnvironment'] = None):
        self.vars: Dict[str, TypeInfo] = {}
        self.functions: Dict[str, Tuple[List[TypeInfo], TypeInfo]] = {}
        self.parent = parent
    
    def declare_var(self, name: str, type_info: TypeInfo):
        """Dichiara una variabile nell'ambiente corrente"""
        if name in self.vars:
            raise TypeCheckError(f"Variable '{name}' already declared")
        self.vars[name] = type_info
    
    def lookup_var(self, name: str) -> Optional[TypeInfo]:
        """Cerca il tipo di una variabile, risalendo gli scope parent"""
        if name in self.vars:
            return self.vars[name]
        if self.parent:
            return self.parent.lookup_var(name)
        return None
    
    def declare_function(self, name: str, param_types: List[TypeInfo], return_type: TypeInfo):
        """Dichiara una funzione"""
        if name in self.functions:
            raise TypeCheckError(f"Function '{name}' already declared")
        self.functions[name] = (param_types, return_type)
    
    def lookup_function(self, name: str) -> Optional[Tuple[List[TypeInfo], TypeInfo]]:
        """Cerca il tipo di una funzione"""
        if name in self.functions:
            return self.functions[name]
        if self.parent:
            return self.parent.lookup_function(name)
        return None


class DualCodeTypeChecker(ASTVisitor):
    """
    Type checker per DualCode basato sulla semantica formale.
    
    Verifica:
    - Tutti gli usi di variabili sono dichiarati
    - Tutti gli operatori ricevono argomenti dei tipi corretti
    - Tutti gli assegnamenti sono type-compatible
    - Tutte le function call hanno arity corretta
    """
    
    def __init__(self):
        self.errors: List[TypeCheckError] = []
        self.current_return_type: Optional[TypeInfo] = None
        
    def check(self, program: Program) -> bool:
        """
        Esegue type checking sul programma.
        
        Returns:
            True se no errors, False se ha errori
        """
        self.errors.clear()
        
        # Primo pass: dichiara funzioni globali
        env = TypeEnvironment()
        
        for stmt in program.statements:
            if isinstance(stmt, FunctionDeclaration):
                self._declare_function(stmt, env)
        
        # Secondo pass: type check
        for stmt in program.statements:
            self._check_statement(stmt, env)
        
        return len(self.errors) == 0
    
    def _declare_function(self, node: FunctionDeclaration, env: TypeEnvironment):
        """Dichiara una funzione nell'ambiente"""
        # Parametri non tipizzati sono trattati come ANY (accettano qualsiasi tipo)
        param_types = [TypeInfo(Type.ANY)] * len(node.parameters)
        return_type = TypeInfo(Type.VOID)
        
        try:
            env.declare_function(node.name, param_types, return_type)
        except TypeCheckError as e:
            self.errors.append(TypeCheckError(e.message, node.line, node.column))
    
    def _check_statement(self, stmt: Statement, env: TypeEnvironment):
        """Type check uno statement"""
        # Implementato via visitor pattern
        old_env = self.current_env
        self.current_env = env
        stmt.accept(self)
        self.current_env = old_env
    
    def _check_expression(self, expr: Expression, env: TypeEnvironment) -> Optional[TypeInfo]:
        """Type check un'espressione e restituisce il suo tipo"""
        old_env = self.current_env
        self.current_env = env
        result = expr.accept(self)
        self.current_env = old_env
        return result
    
    # ========================================================================
    # Visitor Methods
    # ========================================================================
    
    def visit_program(self, node: Program):
        """Non usato - uso check() direttamente"""
        pass
    
    def visit_variable_declaration(self, node: VariableDeclaration):
        """Type check: declare τ x = e"""
        var_type = TypeInfo(node.var_type)
        
        # Dichiara la variabile
        try:
            self.current_env.declare_var(node.name, var_type)
        except TypeCheckError as e:
            self.errors.append(TypeCheckError(e.message, node.line, node.column))
            return
        
        # Se ha initializer, verifica type compatibility
        if node.initializer:
            init_type = self._check_expression(node.initializer, self.current_env)
            if init_type:
                if not self._types_compatible(var_type, init_type):
                    self.errors.append(TypeCheckError(
                        f"Cannot assign {init_type} to {var_type} variable '{node.name}'",
                        node.line, node.column
                    ))
    
    def visit_array_declaration(self, node: ArrayDeclaration):
        """Type check: declare array name = [e1, e2, ...]"""
        # Type check i dimensioni e verificano che siano omogenei
        if node.elements:
            first_type = self._check_expression(node.elements[0], self.current_env)
            
            for elem in node.elements[1:]:
                elem_type = self._check_expression(elem, self.current_env)
                if elem_type and first_type and not self._types_compatible(first_type, elem_type):
                    self.errors.append(TypeCheckError(
                        f"Array elements must be homogeneous",
                        node.line, node.column
                    ))
            
            # Dichiara l'array
            if first_type:
                array_type = TypeInfo(Type.ARRAY, first_type)
            else:
                array_type = TypeInfo(Type.ARRAY)
        else:
            array_type = TypeInfo(Type.ARRAY)
        
        try:
            self.current_env.declare_var(node.name, array_type)
        except TypeCheckError as e:
            self.errors.append(TypeCheckError(e.message, node.line, node.column))
    
    def visit_assignment(self, node: Assignment):
        """Type check: x = e"""
        var_type = self.current_env.lookup_var(node.name)
        
        if var_type is None:
            self.errors.append(TypeCheckError(
                f"Undefined variable '{node.name}'",
                node.line, node.column
            ))
            return
        
        value_type = self._check_expression(node.value, self.current_env)
        
        if value_type and not self._types_compatible(var_type, value_type):
            self.errors.append(TypeCheckError(
                f"Cannot assign {value_type} to {var_type} variable '{node.name}'",
                node.line, node.column
            ))
    
    def visit_block(self, node: Block):
        """Type check: { s1; s2; ... }"""
        # Crea nuovo scope
        new_env = TypeEnvironment(self.current_env)
        
        for stmt in node.statements:
            self._check_statement(stmt, new_env)
    
    def visit_if_statement(self, node: IfStatement):
        """Type check: if c then s1 else s2"""
        # Condition deve essere boolean
        cond_type = self._check_expression(node.condition, self.current_env)
        
        if cond_type and cond_type.base_type != Type.BOOLEAN:
            self.errors.append(TypeCheckError(
                f"If condition must be boolean, got {cond_type}",
                node.line, node.column
            ))
        
        # Type check entrambi i rami
        self._check_statement(node.then_block, self.current_env)
        if node.else_block:
            self._check_statement(node.else_block, self.current_env)
    
    def visit_while_statement(self, node: WhileStatement):
        """Type check: while c do body"""
        # Condition deve essere boolean
        cond_type = self._check_expression(node.condition, self.current_env)
        
        if cond_type and cond_type.base_type != Type.BOOLEAN:
            self.errors.append(TypeCheckError(
                f"While condition must be boolean, got {cond_type}",
                node.line, node.column
            ))
        
        # Type check body
        self._check_statement(node.body, self.current_env)
    
    def visit_for_statement(self, node: ForStatement):
        """Type check: for i from e1 to e2 step e3 do body"""
        # Crea nuovo scope per la variabile loop
        new_env = TypeEnvironment(self.current_env)
        
        # Dichiara la variabile loop come int
        loop_var_type = TypeInfo(Type.INT)
        try:
            new_env.declare_var(node.variable, loop_var_type)
        except TypeCheckError as e:
            self.errors.append(TypeCheckError(e.message, node.line, node.column))
        
        # Type check start, end, step
        start_type = self._check_expression(node.start, self.current_env)
        end_type = self._check_expression(node.end, self.current_env)
        
        if start_type and start_type.base_type not in (Type.INT, Type.FLOAT):
            self.errors.append(TypeCheckError(
                f"For range start must be numeric, got {start_type}",
                node.line, node.column
            ))
        
        if end_type and end_type.base_type not in (Type.INT, Type.FLOAT):
            self.errors.append(TypeCheckError(
                f"For range end must be numeric, got {end_type}",
                node.line, node.column
            ))
        
        if node.step:
            step_type = self._check_expression(node.step, self.current_env)
            if step_type and step_type.base_type not in (Type.INT, Type.FLOAT):
                self.errors.append(TypeCheckError(
                    f"For step must be numeric, got {step_type}",
                    node.line, node.column
                ))
        
        # Type check body
        if node.body:
            self._check_statement(node.body, new_env)
    
    def visit_for_each_statement(self, node: ForEachStatement):
        """Type check: loop through array [until position limit]"""
        # Verifica che sia un array
        array_type = self.current_env.lookup_var(node.array_name)
        
        if array_type is None:
            self.errors.append(TypeCheckError(
                f"Undefined variable '{node.array_name}'",
                node.line, node.column
            ))
            return
        
        if array_type.base_type != Type.ARRAY:
            self.errors.append(TypeCheckError(
                f"'{node.array_name}' is not an array",
                node.line, node.column
            ))
            return
        
        # Type check limit
        if node.limit:
            limit_type = self._check_expression(node.limit, self.current_env)
            if limit_type and limit_type.base_type != Type.INT:
                self.errors.append(TypeCheckError(
                    f"Array loop limit must be int, got {limit_type}",
                    node.line, node.column
                ))
        
        # Crea nuovo environment per il body con la variabile current
        new_env = TypeEnvironment(self.current_env)
        
        # Dichiara la variabile current con il tipo degli elementi
        element_type = array_type.element_type if array_type.element_type else TypeInfo(Type.ANY)
        try:
            new_env.declare_var("current", element_type)
            new_env.declare_var("elemento_corrente", element_type)
            new_env.declare_var("item", element_type)
        except TypeCheckError as e:
            self.errors.append(TypeCheckError(e.message, node.line, node.column))
        
        # Type check body
        if node.body:
            self._check_statement(node.body, new_env)
    
    def visit_function_declaration(self, node: FunctionDeclaration):
        """Type check: function name(...): body"""
        # Crea nuovo environment per la funzione
        func_env = TypeEnvironment(self.current_env)
        
        # Dichiara parametri
        for param in node.parameters:
            try:
                func_env.declare_var(param, TypeInfo(Type.INT))  # Placeholder
            except TypeCheckError as e:
                self.errors.append(TypeCheckError(e.message, node.line, node.column))
        
        # Type check body
        old_return_type = self.current_return_type
        self.current_return_type = TypeInfo(Type.VOID)
        
        self._check_statement(node.body, func_env)
        
        self.current_return_type = old_return_type
    
    def visit_return_statement(self, node: ReturnStatement):
        """Type check: return [e]"""
        # In v1.0 il return type non è annotato, quindi permettiamo qualunque type
        if node.value:
            self._check_expression(node.value, self.current_env)
    
    def visit_print_statement(self, node: PrintStatement):
        """Type check: show e"""
        # Qualunque tipo è ok per print
        self._check_expression(node.expression, self.current_env)
    
    def visit_input_statement(self, node: InputStatement):
        """Type check: read x"""
        # Verifica che x sia dichiarata
        if self.current_env.lookup_var(node.variable_name) is None:
            self.errors.append(TypeCheckError(
                f"Undefined variable '{node.variable_name}'",
                node.line, node.column
            ))
    
    def visit_system_command(self, node):
        """Type check: system "command" """
        # I comandi di sistema non hanno type checking particolare
        # Sono semplicemente eseguiti
        pass
    
    def visit_bash_block(self, node):
        """Type check: bash block """
        # I blocchi bash non hanno type checking
        # Sono semplicemente eseguiti
        pass
    
    def visit_array_operation(self, node: ArrayOperation):
        """Type check: operazioni su array"""
        array_type = self.current_env.lookup_var(node.array_name)
        
        if array_type is None:
            self.errors.append(TypeCheckError(
                f"Undefined variable '{node.array_name}'",
                node.line, node.column
            ))
            return
        
        if array_type.base_type != Type.ARRAY:
            self.errors.append(TypeCheckError(
                f"'{node.array_name}' is not an array",
                node.line, node.column
            ))
            return
        
        if node.op_type == ArrayOpType.APPEND:
            # Verifica che il valore sia compatibile con l'element type
            value_type = self._check_expression(node.value, self.current_env)
            if value_type and array_type.element_type:
                if not self._types_compatible(array_type.element_type, value_type):
                    self.errors.append(TypeCheckError(
                        f"Cannot append {value_type} to array<{array_type.element_type}>",
                        node.line, node.column
                    ))
        
        elif node.op_type == ArrayOpType.INSERT:
            # Verifica indice
            index_type = self._check_expression(node.index, self.current_env)
            if index_type and index_type.base_type != Type.INT:
                self.errors.append(TypeCheckError(
                    f"Array index must be int, got {index_type}",
                    node.line, node.column
                ))
            
            # Verifica valore
            value_type = self._check_expression(node.value, self.current_env)
            if value_type and array_type.element_type:
                if not self._types_compatible(array_type.element_type, value_type):
                    self.errors.append(TypeCheckError(
                        f"Cannot insert {value_type} to array<{array_type.element_type}>",
                        node.line, node.column
                    ))
        
        elif node.op_type == ArrayOpType.REMOVE:
            # Verifica indice
            index_type = self._check_expression(node.index, self.current_env)
            if index_type and index_type.base_type != Type.INT:
                self.errors.append(TypeCheckError(
                    f"Array index must be int, got {index_type}",
                    node.line, node.column
                ))
    
    def visit_expression_statement(self, node: ExpressionStatement):
        """Type check: e (expression statement)"""
        self._check_expression(node.expression, self.current_env)
    
    def visit_binary_expression(self, node: BinaryExpression) -> Optional[TypeInfo]:
        """Type check: e1 op e2"""
        left_type = self._check_expression(node.left, self.current_env)
        right_type = self._check_expression(node.right, self.current_env)
        
        if not left_type or not right_type:
            return None
        
        # Verifica type compatibility per operator
        return self._check_binary_op(left_type, right_type, node.operator, node)
    
    def visit_unary_expression(self, node: UnaryExpression) -> Optional[TypeInfo]:
        """Type check: op e"""
        operand_type = self._check_expression(node.operand, self.current_env)
        
        if not operand_type:
            return None
        
        if node.operator == UnaryOperator.NEGATE:
            if operand_type.base_type not in (Type.INT, Type.FLOAT):
                self.errors.append(TypeCheckError(
                    f"Unary '-' requires numeric type, got {operand_type}",
                    node.line, node.column
                ))
                return None
            return operand_type
        
        if node.operator == UnaryOperator.NOT:
            if operand_type.base_type != Type.BOOLEAN:
                self.errors.append(TypeCheckError(
                    f"Unary '!' requires boolean, got {operand_type}",
                    node.line, node.column
                ))
                return None
            return TypeInfo(Type.BOOLEAN)
        
        return None
    
    def visit_literal(self, node: Literal) -> Optional[TypeInfo]:
        """Type check: c (literal)"""
        return node.type_info
    
    def visit_variable_reference(self, node: VariableReference) -> Optional[TypeInfo]:
        """Type check: x (variable reference)"""
        var_type = self.current_env.lookup_var(node.name)
        
        if var_type is None:
            self.errors.append(TypeCheckError(
                f"Undefined variable '{node.name}'",
                node.line, node.column
            ))
            return None
        
        return var_type
    
    def visit_function_call(self, node: FunctionCall) -> Optional[TypeInfo]:
        """Type check: f(e1, e2, ...)"""
        # Verifica che la funzione sia dichiarata
        func_signature = self.current_env.lookup_function(node.name)
        
        if func_signature is None:
            self.errors.append(TypeCheckError(
                f"Undefined function '{node.name}'",
                node.line, node.column
            ))
            return None
        
        param_types, return_type = func_signature
        
        # Verifica arity
        if len(node.arguments) != len(param_types):
            self.errors.append(TypeCheckError(
                f"Function '{node.name}' expects {len(param_types)} arguments, got {len(node.arguments)}",
                node.line, node.column
            ))
            return None
        
        # Type check argomenti
        for i, arg in enumerate(node.arguments):
            arg_type = self._check_expression(arg, self.current_env)
            if arg_type and not self._types_compatible(param_types[i], arg_type):
                self.errors.append(TypeCheckError(
                    f"Argument {i} of '{node.name}' has type {arg_type}, expected {param_types[i]}",
                    node.line, node.column
                ))
        
        return return_type
    
    def visit_array_access(self, node: ArrayAccess) -> Optional[TypeInfo]:
        """Type check: a[i]"""
        array_type = self.current_env.lookup_var(node.array_name)
        
        if array_type is None:
            self.errors.append(TypeCheckError(
                f"Undefined variable '{node.array_name}'",
                node.line, node.column
            ))
            return None
        
        if array_type.base_type != Type.ARRAY:
            self.errors.append(TypeCheckError(
                f"'{node.array_name}' is not an array",
                node.line, node.column
            ))
            return None
        
        # Type check index
        index_type = self._check_expression(node.index, self.current_env)
        if index_type and index_type.base_type != Type.INT:
            self.errors.append(TypeCheckError(
                f"Array index must be int, got {index_type}",
                node.line, node.column
            ))
        
        return array_type.element_type if array_type.element_type else None
    
    def visit_array_element_access(self, node) -> Optional[TypeInfo]:
        """Type check: first/last element of array"""
        array_type = self.current_env.lookup_var(node.array_name)
        
        if array_type is None:
            self.errors.append(TypeCheckError(
                f"Undefined variable '{node.array_name}'",
                node.line, node.column
            ))
            return None
        
        if array_type.base_type != Type.ARRAY:
            self.errors.append(TypeCheckError(
                f"'{node.array_name}' is not an array",
                node.line, node.column
            ))
            return None
        
        return array_type.element_type if array_type.element_type else None
    
    def visit_array_length_access(self, node) -> Optional[TypeInfo]:
        """Type check: length/size of array"""
        array_type = self.current_env.lookup_var(node.array_name)
        
        if array_type is None:
            self.errors.append(TypeCheckError(
                f"Undefined variable '{node.array_name}'",
                node.line, node.column
            ))
            return None
        
        if array_type.base_type != Type.ARRAY:
            self.errors.append(TypeCheckError(
                f"'{node.array_name}' is not an array",
                node.line, node.column
            ))
            return None
        
        return TypeInfo(Type.INT)  # Array length is always INT
    
    def visit_array_sum(self, node) -> Optional[TypeInfo]:
        """Type check: sum of array elements"""
        array_type = self.current_env.lookup_var(node.array_name)
        
        if array_type is None:
            self.errors.append(TypeCheckError(
                f"Undefined variable '{node.array_name}'",
                node.line, node.column
            ))
            return None
        
        if array_type.base_type != Type.ARRAY:
            self.errors.append(TypeCheckError(
                f"'{node.array_name}' is not an array",
                node.line, node.column
            ))
            return None
        
        # Type check indices if provided
        if node.indices:
            for idx_expr in node.indices:
                idx_type = idx_expr.accept(self)
                if idx_type and idx_type.base_type != Type.INT:
                    self.errors.append(TypeCheckError(
                        f"Array index must be integer, got {idx_type.base_type.name}",
                        idx_expr.line, idx_expr.column
                    ))
        
        # Sum returns FLOAT (or INT if all elements are int, but we return FLOAT to be safe)
        return TypeInfo(Type.FLOAT)
    
    # ========================================================================
    # Helper Methods
    # ========================================================================
    
    def _types_compatible(self, expected: TypeInfo, actual: TypeInfo) -> bool:
        """Verifica se actual è compatibile con expected"""
        # Se il tipo atteso è ANY, accetta qualsiasi tipo
        if expected.base_type == Type.ANY:
            return True
        
        if expected == actual:
            return True
        
        # Int può essere promosso a float
        if expected.base_type == Type.FLOAT and actual.base_type == Type.INT:
            return True
        
        return False
    
    def _check_binary_op(self, left: TypeInfo, right: TypeInfo, 
                        op: BinaryOperator, node: BinaryExpression) -> Optional[TypeInfo]:
        """Verifica type safety per operazione binaria"""
        
        # Aritmetica
        if op in (BinaryOperator.ADD, BinaryOperator.SUBTRACT, 
                 BinaryOperator.MULTIPLY, BinaryOperator.DIVIDE):
            
            if op == BinaryOperator.ADD:
                # Speciale: concatenazione di stringhe
                if left.base_type == Type.STRING or right.base_type == Type.STRING:
                    return TypeInfo(Type.STRING)
            
            # Entrambi numerici
            if left.base_type not in (Type.INT, Type.FLOAT):
                self.errors.append(TypeCheckError(
                    f"Left operand of '{op}' must be numeric, got {left}",
                    node.line, node.column
                ))
                return None
            
            if right.base_type not in (Type.INT, Type.FLOAT):
                self.errors.append(TypeCheckError(
                    f"Right operand of '{op}' must be numeric, got {right}",
                    node.line, node.column
                ))
                return None
            
            # Risultato type
            if left.base_type == Type.FLOAT or right.base_type == Type.FLOAT:
                return TypeInfo(Type.FLOAT)
            else:
                return TypeInfo(Type.INT)
        
        # Confronti
        if op in (BinaryOperator.GREATER, BinaryOperator.LESS,
                 BinaryOperator.GREATER_EQUAL, BinaryOperator.LESS_EQUAL):
            
            if left.base_type not in (Type.INT, Type.FLOAT):
                self.errors.append(TypeCheckError(
                    f"Left operand of '{op}' must be numeric, got {left}",
                    node.line, node.column
                ))
            
            if right.base_type not in (Type.INT, Type.FLOAT):
                self.errors.append(TypeCheckError(
                    f"Right operand of '{op}' must be numeric, got {right}",
                    node.line, node.column
                ))
            
            return TypeInfo(Type.BOOLEAN)
        
        # Uguaglianza/disuguaglianza
        if op in (BinaryOperator.EQUAL, BinaryOperator.NOT_EQUAL):
            return TypeInfo(Type.BOOLEAN)
        
        # Logica
        if op in (BinaryOperator.AND, BinaryOperator.OR):
            if left.base_type != Type.BOOLEAN:
                self.errors.append(TypeCheckError(
                    f"Left operand of '{op}' must be boolean, got {left}",
                    node.line, node.column
                ))
            
            if right.base_type != Type.BOOLEAN:
                self.errors.append(TypeCheckError(
                    f"Right operand of '{op}' must be boolean, got {right}",
                    node.line, node.column
                ))
            
            return TypeInfo(Type.BOOLEAN)
        
        return None
    
    def get_errors(self) -> List[TypeCheckError]:
        """Restituisce tutti gli errori di type checking"""
        return self.errors.copy()
    
    def has_errors(self) -> bool:
        """Verifica se ci sono errori"""
        return len(self.errors) > 0


def type_check(program: Program) -> Tuple[bool, List[str]]:
    """
    Utility function per type checking.
    
    Returns:
        (success, error_messages)
    """
    checker = DualCodeTypeChecker()
    checker.current_env = TypeEnvironment()
    success = checker.check(program)
    errors = [str(e) for e in checker.get_errors()]
    return success, errors
