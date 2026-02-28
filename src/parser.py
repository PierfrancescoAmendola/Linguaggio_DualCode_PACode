"""
DualCode Parser
Parser ricorsivo discendente per DualCode.
Converte una sequenza di token in un AST.
"""

from typing import List, Optional
from tokens import Token, TokenType
from ast_nodes import *
from type_system import Type, TypeInfo, keyword_to_type


class ParseError(Exception):
    """Eccezione per errori di parsing"""
    def __init__(self, message: str, token: Token):
        super().__init__(f"Errore di parsing alla riga {token.line}, colonna {token.column}: {message}")
        self.token = token


class Parser:
    """
    Parser ricorsivo discendente LL(1) per DualCode.
    
    Grammatica completa implementata secondo le specifiche EBNF.
    """
    
    def __init__(self, tokens: List[Token], source: str = ""):
        self.tokens = tokens
        self.current = 0
        self.source = source
    
    # ========================================================================
    # Main parsing methods
    # ========================================================================
    
    def parse(self) -> Program:
        """
        Punto di ingresso: parse dell'intero programma.
        
        program = { statement } ;
        """
        statements = []
        
        while not self.is_at_end():
            stmt = self.parse_statement()
            if stmt:
                statements.append(stmt)
        
        return Program(statements)
    
    def parse_statement(self) -> Optional[Statement]:
        """
        Parsing di uno statement.
        
        statement = variable_declaration
                  | array_declaration
                  | assignment
                  | if_statement
                  | while_statement
                  | for_statement
                  | function_declaration
                  | return_statement
                  | print_statement
                  | input_statement
                  | array_operation
                  | expression_statement
        """
        token = self.peek()
        
        # Variable declaration
        if token.type == TokenType.DECLARE:
            return self.parse_variable_or_array_declaration()
        
        # Control flow
        if token.type == TokenType.IF:
            return self.parse_if_statement()
        
        if token.type == TokenType.WHILE:
            return self.parse_while_statement()
        
        if token.type == TokenType.FOR:
            return self.parse_for_statement()
        
        if token.type in (TokenType.LOOP, TokenType.THROUGH):
            return self.parse_for_each_statement()
        
        # Functions
        if token.type == TokenType.FUNCTION:
            return self.parse_function_declaration()
        
        if token.type == TokenType.RETURN:
            return self.parse_return_statement()
        
        # I/O
        if token.type == TokenType.SHOW:
            return self.parse_print_statement()
        
        if token.type == TokenType.READ:
            return self.parse_input_statement()
        
        # System commands
        if token.type in (TokenType.SYSTEM, TokenType.BASH):
            return self.parse_system_command()
        
        # Bash code blocks
        if token.type == TokenType.BASH_CODE:
            return self.parse_bash_code_block()
        
        # Array operations
        if token.type in (TokenType.APPEND, TokenType.INSERT, TokenType.REMOVE):
            return self.parse_array_operation()
        
        # Increment/Decrement (syntactic sugar per assignment)
        if token.type in (TokenType.INCREMENT, TokenType.DECREMENT):
            return self.parse_increment_decrement()
        
        # Assignment o expression statement
        # Lookahead per distinguere
        if token.type == TokenType.IDENTIFIER:
            next_token = self.peek_ahead(1)
            if next_token and next_token.type == TokenType.ASSIGN:
                return self.parse_assignment()
        
        # Expression statement (es: function call)
        return self.parse_expression_statement()
    
    # ========================================================================
    # Declarations
    # ========================================================================
    
    def parse_variable_or_array_declaration(self) -> Statement:
        """
        Distingue tra dichiarazione di variabile e array.
        """
        self.consume(TokenType.DECLARE, "Expected 'declare'")
        
        # Lookahead per capire se è array
        type_token = self.peek()
        
        if type_token.type == TokenType.ARRAY:
            return self.parse_array_declaration_body()
        else:
            return self.parse_variable_declaration_body()
    
    def parse_variable_declaration_body(self) -> VariableDeclaration:
        """
        variable_declaration = type identifier [ "=" expression ]
        """
        line, col = self.peek().line, self.peek().column
        
        # Type
        type_token = self.advance()
        if type_token.type not in (TokenType.INT, TokenType.FLOAT_TYPE, 
                                   TokenType.STRING_TYPE, TokenType.BOOLEAN):
            raise ParseError(f"Expected type, got {type_token.type}", type_token)
        
        var_type = self.token_type_to_type(type_token.type)
        
        # Identifier
        name_token = self.consume(TokenType.IDENTIFIER, "Expected variable name")
        name = name_token.lexeme
        
        # Optional initializer
        initializer = None
        if self.match(TokenType.ASSIGN):
            initializer = self.parse_expression()
        
        return VariableDeclaration(name, var_type, initializer, line, col)
    
    def parse_array_declaration_body(self) -> ArrayDeclaration:
        """
        array_declaration = "array" identifier [ "=" "[" expression_list "]" ]
        """
        line, col = self.peek().line, self.peek().column
        
        self.consume(TokenType.ARRAY, "Expected 'array'")
        name_token = self.consume(TokenType.IDENTIFIER, "Expected array name")
        name = name_token.lexeme
        
        elements = []
        if self.match(TokenType.ASSIGN):
            self.consume(TokenType.LBRACKET, "Expected '['")
            
            if not self.check(TokenType.RBRACKET):
                elements.append(self.parse_expression())
                while self.match(TokenType.COMMA):
                    elements.append(self.parse_expression())
            
            self.consume(TokenType.RBRACKET, "Expected ']'")
        
        return ArrayDeclaration(name, elements, line, col)
    
    def parse_assignment(self) -> Assignment:
        """
        assignment = identifier "=" expression
        """
        line, col = self.peek().line, self.peek().column
        
        name_token = self.consume(TokenType.IDENTIFIER, "Expected variable name")
        name = name_token.lexeme
        
        self.consume(TokenType.ASSIGN, "Expected '='")
        value = self.parse_expression()
        
        return Assignment(name, value, line, col)
    
    # ========================================================================
    # Control Flow
    # ========================================================================
    
    def parse_if_statement(self) -> IfStatement:
        """
        if_statement = "if" expression "then" ":" block [ "else" ":" block ]
        """
        line, col = self.peek().line, self.peek().column
        
        self.consume(TokenType.IF, "Expected 'if'")
        condition = self.parse_expression()
        self.consume(TokenType.THEN, "Expected 'then'")
        self.consume(TokenType.COLON, "Expected ':'")
        
        then_block = self.parse_block()
        
        else_block = None
        if self.match(TokenType.ELSE):
            self.consume(TokenType.COLON, "Expected ':'")
            else_block = self.parse_block()
        
        return IfStatement(condition, then_block, else_block, line, col)
    
    def parse_while_statement(self) -> WhileStatement:
        """
        while_statement = "while" expression "do" ":" block
        """
        line, col = self.peek().line, self.peek().column
        
        self.consume(TokenType.WHILE, "Expected 'while'")
        condition = self.parse_expression()
        self.consume(TokenType.DO, "Expected 'do'")
        self.consume(TokenType.COLON, "Expected ':'")
        
        body = self.parse_block()
        
        return WhileStatement(condition, body, line, col)
    
    def parse_for_statement(self) -> ForStatement:
        """
        for_statement = "for" identifier "from" expression "to" expression 
                        [ "step" expression ] ":" block
        """
        line, col = self.peek().line, self.peek().column
        
        self.consume(TokenType.FOR, "Expected 'for'")
        var_token = self.consume(TokenType.IDENTIFIER, "Expected loop variable")
        variable = var_token.lexeme
        
        self.consume(TokenType.FROM, "Expected 'from'")
        start = self.parse_expression()
        
        self.consume(TokenType.TO, "Expected 'to'")
        end = self.parse_expression()
        
        step = None
        if self.match(TokenType.STEP):
            step = self.parse_expression()
        
        self.consume(TokenType.COLON, "Expected ':'")
        body = self.parse_block()
        
        return ForStatement(variable, start, end, step, body, line, col)
    
    def parse_for_each_statement(self) -> ForEachStatement:
        """
        for_each_statement = ("loop" "through" | "scorri") identifier 
                            [ ("until" | "fino") ("position" | "posizione") expression ]
                            ( ":" block | "do" statements ("done" | "fine") )
        
        Esempi:
        loop through array:
        {
            show current
        }
        
        loop through array
        do
            show current
        done
        
        scorri array:
        {
            show current
        }
        """
        line, col = self.peek().line, self.peek().column
        
        # Riconosci "loop through" oppure "scorri"
        if self.match(TokenType.LOOP):
            self.consume(TokenType.THROUGH, "Expected 'through' after 'loop'")
        elif self.match(TokenType.THROUGH):
            # "scorri" da solo (senza "loop")
            pass
        else:
            raise ParseError("Expected 'loop' or 'scorri'", self.peek())
        
        array_token = self.consume(TokenType.IDENTIFIER, "Expected array name")
        array_name = array_token.lexeme
        
        limit = None
        if self.match(TokenType.UNTIL):
            # Opzionale: fino alla posizione X oppure fino a X
            if self.check(TokenType.AT):
                self.advance()  # consume AT (alla)
            if self.check(TokenType.INDEX):
                self.advance()  # consume INDEX (posizione)
            limit = self.parse_expression()
        
        # Check se usa ":" (block-style) o "do" (do-done style)
        if self.check(TokenType.COLON):
            self.consume(TokenType.COLON, "Expected ':'")
            body = self.parse_block()
        elif self.check(TokenType.DO):
            self.consume(TokenType.DO, "Expected 'do'")
            # Parse statements fino a 'done' o 'fine'
            statements = []
            while not self.check_keyword_text(['done', 'fine']) and not self.is_at_end():
                stmt = self.parse_statement()
                if stmt:
                    statements.append(stmt)
            
            # Consuma 'done' o 'fine'
            if not self.match(TokenType.IDENTIFIER):
                raise ParseError("Expected 'done' or 'fine'", self.peek())
            
            body = Block(statements, line, col)
        else:
            raise ParseError("Expected ':' or 'do' after array name", self.peek())
        
        return ForEachStatement(array_name, body, limit, line, col)
    
    def parse_block(self) -> Block:
        """
        block = "{" { statement } "}"
        """
        line, col = self.peek().line, self.peek().column
        
        self.consume(TokenType.LBRACE, "Expected '{'")
        
        statements = []
        while not self.check(TokenType.RBRACE) and not self.is_at_end():
            stmt = self.parse_statement()
            if stmt:
                statements.append(stmt)
        
        self.consume(TokenType.RBRACE, "Expected '}'")
        
        return Block(statements, line, col)
    
    # ========================================================================
    # Functions
    # ========================================================================
    
    def parse_function_declaration(self) -> FunctionDeclaration:
        """
        function_declaration = "function" identifier "(" [ parameter_list ] ")" ":" block
        """
        line, col = self.peek().line, self.peek().column
        
        self.consume(TokenType.FUNCTION, "Expected 'function'")
        name_token = self.consume(TokenType.IDENTIFIER, "Expected function name")
        name = name_token.lexeme
        
        self.consume(TokenType.LPAREN, "Expected '('")
        
        parameters = []
        if not self.check(TokenType.RPAREN):
            param_token = self.consume(TokenType.IDENTIFIER, "Expected parameter name")
            parameters.append(param_token.lexeme)
            
            while self.match(TokenType.COMMA):
                param_token = self.consume(TokenType.IDENTIFIER, "Expected parameter name")
                parameters.append(param_token.lexeme)
        
        self.consume(TokenType.RPAREN, "Expected ')'")
        self.consume(TokenType.COLON, "Expected ':'")
        
        body = self.parse_block()
        
        return FunctionDeclaration(name, parameters, body, None, line, col)
    
    def parse_return_statement(self) -> ReturnStatement:
        """
        return_statement = "return" [ expression ]
        """
        line, col = self.peek().line, self.peek().column
        
        self.consume(TokenType.RETURN, "Expected 'return'")
        
        # Return può essere seguito da un'espressione o niente
        value = None
        if not self.check(TokenType.RBRACE) and not self.is_at_end():
            # Lookahead per evitare di parsare '}' come expression
            value = self.parse_expression()
        
        return ReturnStatement(value, line, col)
    
    # ========================================================================
    # I/O
    # ========================================================================
    
    def parse_print_statement(self) -> PrintStatement:
        """
        print_statement = "show" expression
        """
        line, col = self.peek().line, self.peek().column
        
        self.consume(TokenType.SHOW, "Expected 'show'")
        expression = self.parse_expression()
        
        return PrintStatement(expression, line, col)
    
    def parse_input_statement(self) -> InputStatement:
        """
        input_statement = "read" identifier
        """
        line, col = self.peek().line, self.peek().column
        
        self.consume(TokenType.READ, "Expected 'read'")
        var_token = self.consume(TokenType.IDENTIFIER, "Expected variable name")
        
        return InputStatement(var_token.lexeme, line, col)
    
    def parse_system_command(self) -> Statement:
        """
        system_command = ("system" | "bash" | "sistema") string_literal
                       | "bash" ":" "{" bash_code "}"
        
        Esempi:
        system "ls -la"
        bash "mkdir folder"
        sistema "cat file.txt"
        bash:
        {
            if [ "$nome" == "Mario" ]; then
                echo "è mario"
            fi
        }
        """
        line, col = self.peek().line, self.peek().column
        cmd_token = self.advance()
        
        # Check se è bash: { ... } (bash block)
        if cmd_token.type == TokenType.BASH and self.peek().type == TokenType.COLON:
            return self.parse_bash_block()
        
        # Altrimenti è un comando semplice
        if self.match(TokenType.STRING):
            command = self.previous().literal
            return SystemCommandStatement(command, line, col)
        else:
            raise ParseError("Expected string after 'system'/'bash'/'sistema'", self.peek())
    
    def parse_bash_block(self) -> BashBlockStatement:
        """
        bash_block = "bash" ":" "{" bash_code_string "}"
        
        Il lexer ha già estratto il codice bash come token STRING.
        """
        line, col = self.peek().line, self.peek().column
        
        # Consuma ':'
        self.consume(TokenType.COLON, "Expected ':' after 'bash'")
        
        # Consuma '{'
        self.consume(TokenType.LBRACE, "Expected '{' after 'bash:'")
        
        # Il prossimo token dovrebbe essere STRING con il bash code
        if self.peek().type == TokenType.STRING:
            bash_code = self.previous().literal if self.match(TokenType.STRING) else ""
        else:
            bash_code = ""
        
        # Consuma '}'
        self.consume(TokenType.RBRACE, "Expected '}' to close bash block")
        
        return BashBlockStatement(bash_code, line, col)
    
    def parse_bash_code_block(self) -> BashBlockStatement:
        """
        bash_code_block = "bash_code" ":" bash_content "end_bash"
                        | "codice_bash" ":" bash_content "fine_bash"
        
        Estrae il contenuto bash tra bash_code: e end_bash come stringa grezza.
        Preserva newlines e indentation della fonte originale.
        """
        line, col = self.peek().line, self.peek().column
        
        # Consuma 'bash_code' o 'codice_bash'
        self.advance()  # bash_code o codice_bash
        
        # Consuma ':'
        self.consume(TokenType.COLON, "Expected ':' after 'bash_code'")
        
        # Estrai tutto il contenuto fino a end_bash/fine_bash
        bash_content_tokens = []
        
        while not self.is_at_end() and self.peek().type != TokenType.END_BASH:
            token = self.peek()
            bash_content_tokens.append(token)
            self.advance()
        
        # Consuma 'end_bash' / 'fine_bash'
        self.consume(TokenType.END_BASH, "Expected 'end_bash' or 'fine_bash' to close bash block")
        
        # Ricostruisci il codice bash dai token, preservando newlines
        bash_code = self._reconstruct_bash_code(bash_content_tokens)
        
        return BashBlockStatement(bash_code, line, col)
    
    def _reconstruct_bash_code(self, tokens: List[Token]) -> str:
        """
        Ricostruisce il codice bash dai token preservando newlines e spacing.
        Aggiunge uno spazio dopo ogni lexeme (tranne quelli che iniziano con un operatore),
        e aggiunge newline quando il token è su una riga diversa dal precedente.
        """
        if not tokens:
            return ""
        
        result = []
        prev_line = tokens[0].line
        
        for i, token in enumerate(tokens):
            # Se il token è su una riga diversa, aggiungi newline
            if token.line > prev_line:
                # Aggiungi newline per ogni linea saltata
                for _ in range(token.line - prev_line):
                    result.append('\n')
            
            # Aggiungi il lexeme
            result.append(token.lexeme)
            
            # Aggiungi spazio dopo il lexeme, a meno che il prossimo token inizi con punteggiatura
            if i < len(tokens) - 1:
                next_token = tokens[i + 1]
                if next_token.line == token.line:
                    # Stesso riga: aggiungi spazio normalmente
                    result.append(' ')
            
            prev_line = token.line
        
        return "".join(result)
    
    # ========================================================================
    # Array Operations
    # ========================================================================
    
    def parse_array_operation(self) -> ArrayOperation:
        """
        array_operation = ("append" expression "to" identifier)
                        | ("insert" expression "at" "index" expression "in" identifier)
                        | ("remove" "element" "at" expression "from" identifier)
        """
        line, col = self.peek().line, self.peek().column
        
        op_token = self.advance()
        
        if op_token.type == TokenType.APPEND:
            # append <value> to/in <array>
            value = self.parse_expression()
            if not self.match(TokenType.TO) and not self.match(TokenType.IN):
                raise ParseError("Expected 'to' or 'in' after append value")
            array_token = self.consume(TokenType.IDENTIFIER, "Expected array name")
            return ArrayOperation(ArrayOpType.APPEND, array_token.lexeme, value, None, line, col)
        
        elif op_token.type == TokenType.INSERT:
            # insert <value> at index <index> in <array>
            value = self.parse_expression()
            self.consume(TokenType.AT, "Expected 'at'")
            self.consume(TokenType.INDEX, "Expected 'index'")
            index = self.parse_expression()
            self.consume(TokenType.IN, "Expected 'in'")
            array_token = self.consume(TokenType.IDENTIFIER, "Expected array name")
            return ArrayOperation(ArrayOpType.INSERT, array_token.lexeme, value, index, line, col)
        
        elif op_token.type == TokenType.REMOVE:
            # remove element at <index> from <array>
            self.consume(TokenType.ELEMENT, "Expected 'element'")
            self.consume(TokenType.AT, "Expected 'at'")
            index = self.parse_expression()
            self.consume(TokenType.FROM, "Expected 'from'")
            array_token = self.consume(TokenType.IDENTIFIER, "Expected array name")
            return ArrayOperation(ArrayOpType.REMOVE, array_token.lexeme, None, index, line, col)
        
        else:
            raise ParseError(f"Unknown array operation: {op_token.type}", op_token)
    
    def parse_increment_decrement(self) -> Assignment:
        """
        Syntactic sugar: increment x by 5 → x = x + 5
        """
        line, col = self.peek().line, self.peek().column
        
        op_token = self.advance()  # INCREMENT o DECREMENT
        var_token = self.consume(TokenType.IDENTIFIER, "Expected variable name")
        self.consume(TokenType.BY, "Expected 'by'")
        amount = self.parse_expression()
        
        # Crea un'espressione x + amount o x - amount
        var_ref = VariableReference(var_token.lexeme, line, col)
        
        if op_token.type == TokenType.INCREMENT:
            value = BinaryExpression(var_ref, BinaryOperator.ADD, amount, line, col)
        else:  # DECREMENT
            value = BinaryExpression(var_ref, BinaryOperator.SUBTRACT, amount, line, col)
        
        return Assignment(var_token.lexeme, value, line, col)
    
    def parse_expression_statement(self) -> ExpressionStatement:
        """
        expression_statement = expression
        """
        line, col = self.peek().line, self.peek().column
        expression = self.parse_expression()
        return ExpressionStatement(expression, line, col)
    
    # ========================================================================
    # Expressions (precedence climbing)
    # ========================================================================
    
    def parse_expression(self) -> Expression:
        """expression = logical_or"""
        return self.parse_logical_or()
    
    def parse_logical_or(self) -> Expression:
        """logical_or = logical_and { "or" logical_and }"""
        expr = self.parse_logical_and()
        
        while self.match(TokenType.OR):
            operator = BinaryOperator.OR
            right = self.parse_logical_and()
            expr = BinaryExpression(expr, operator, right, expr.line, expr.column)
        
        return expr
    
    def parse_logical_and(self) -> Expression:
        """logical_and = equality { "and" equality }"""
        expr = self.parse_equality()
        
        while self.match(TokenType.AND):
            operator = BinaryOperator.AND
            right = self.parse_equality()
            expr = BinaryExpression(expr, operator, right, expr.line, expr.column)
        
        return expr
    
    def parse_equality(self) -> Expression:
        """equality = comparison { ( "==" | "!=" ) comparison }"""
        expr = self.parse_comparison()
        
        while True:
            if self.match(TokenType.EQUAL):
                operator = BinaryOperator.EQUAL
            elif self.match(TokenType.NOT_EQUAL):
                operator = BinaryOperator.NOT_EQUAL
            else:
                break
            
            right = self.parse_comparison()
            expr = BinaryExpression(expr, operator, right, expr.line, expr.column)
        
        return expr
    
    def parse_comparison(self) -> Expression:
        """
        comparison = term { ( ">" | "<" | ">=" | "<=" 
                    | "is greater than" | "is less than" ) term }
        """
        expr = self.parse_term()
        
        while True:
            operator = None
            
            if self.match(TokenType.GREATER_THAN):
                operator = BinaryOperator.GREATER
            elif self.match(TokenType.LESS_THAN):
                operator = BinaryOperator.LESS
            elif self.match(TokenType.GREATER_EQUAL):
                operator = BinaryOperator.GREATER_EQUAL
            elif self.match(TokenType.LESS_EQUAL):
                operator = BinaryOperator.LESS_EQUAL
            # Verbal comparisons: "is greater than", "è maggiore di"
            elif self.match(TokenType.IS):
                if self.match(TokenType.GREATER):
                    # Accetta sia 'than' (EN) che 'di' (IT) / 'of'
                    if not self.match(TokenType.THAN, TokenType.OF):
                        raise ParseError("Expected 'than' or 'di' after 'greater'", self.peek())
                    operator = BinaryOperator.GREATER
                elif self.match(TokenType.LESS):
                    # Accetta sia 'than' (EN) che 'di' (IT) / 'of'
                    if not self.match(TokenType.THAN, TokenType.OF):
                        raise ParseError("Expected 'than' or 'di' after 'less'", self.peek())
                    operator = BinaryOperator.LESS
                elif self.match(TokenType.EQUAL_WORD):
                    self.consume(TokenType.TO, "Expected 'to' after 'equal'")
                    operator = BinaryOperator.EQUAL
                elif self.match(TokenType.NOTEQUAL_WORD):
                    self.consume(TokenType.FROM, "Expected 'from' after 'different'")
                    operator = BinaryOperator.NOT_EQUAL
                else:
                    raise ParseError("Expected 'greater', 'less', 'equal', or 'different' after 'is'", self.peek())
            else:
                break
            
            right = self.parse_term()
            expr = BinaryExpression(expr, operator, right, expr.line, expr.column)
        
        return expr
    
    def parse_term(self) -> Expression:
        """term = factor { ("+" | "-") factor }"""
        expr = self.parse_factor()
        
        while True:
            if self.match(TokenType.PLUS):
                operator = BinaryOperator.ADD
            elif self.match(TokenType.MINUS):
                operator = BinaryOperator.SUBTRACT
            else:
                break
            
            right = self.parse_factor()
            expr = BinaryExpression(expr, operator, right, expr.line, expr.column)
        
        return expr
    
    def parse_factor(self) -> Expression:
        """factor = unary { ("*" | "/") unary }"""
        expr = self.parse_unary()
        
        while True:
            if self.match(TokenType.MULTIPLY):
                operator = BinaryOperator.MULTIPLY
            elif self.match(TokenType.DIVIDE):
                operator = BinaryOperator.DIVIDE
            else:
                break
            
            right = self.parse_unary()
            expr = BinaryExpression(expr, operator, right, expr.line, expr.column)
        
        return expr
    
    def parse_unary(self) -> Expression:
        """unary = ( "!" | "-" ) unary | primary"""
        if self.match(TokenType.BANG):
            operator = UnaryOperator.NOT
            operand = self.parse_unary()
            return UnaryExpression(operator, operand)
        
        if self.match(TokenType.MINUS):
            operator = UnaryOperator.NEGATE
            operand = self.parse_unary()
            return UnaryExpression(operator, operand)
        
        return self.parse_primary()
    
    def parse_primary(self) -> Expression:
        """
        primary = number | string | boolean | identifier 
                | "(" expression ")" | function_call | array_access
                | first/last element of array | length of array
        """
        line, col = self.peek().line, self.peek().column
        
        # First/Last element of array (primo/ultimo elemento di array)
        if self.check(TokenType.FIRST) or self.check(TokenType.LAST):
            if self.match(TokenType.FIRST):
                position = "first"
            else:
                self.advance()  # consume LAST
                position = "last"
            
            self.consume(TokenType.ELEMENT, "Expected 'element' after 'first'/'last'")
            self.consume(TokenType.OF, "Expected 'of' after 'element'")
            array_name = self.consume(TokenType.IDENTIFIER, "Expected array name").lexeme
            return ArrayElementAccess(position, array_name, line, col)
        
        # Length/Size of array (lunghezza/dimensione di array)
        if self.check(TokenType.LENGTH) or self.check(TokenType.SIZE):
            if self.match(TokenType.LENGTH):
                pass  # consume LENGTH
            else:
                self.advance()  # consume SIZE
            
            self.consume(TokenType.OF, "Expected 'of' after 'length'/'size'")
            array_name = self.consume(TokenType.IDENTIFIER, "Expected array name").lexeme
            return ArrayLengthAccess(array_name, line, col)
        
        # How many elements of array (quanti elementi di array)
        if self.match(TokenType.HOW):
            self.consume(TokenType.MANY, "Expected 'many' after 'how'")
            self.consume(TokenType.ELEMENTS, "Expected 'elements' after 'how many'")
            self.consume(TokenType.OF, "Expected 'of' after 'elements'")
            array_name = self.consume(TokenType.IDENTIFIER, "Expected array name").lexeme
            return ArrayLengthAccess(array_name, line, col)
        
        # Sum of array elements (somma elementi di array / sometotal di array)
        if self.match(TokenType.SUM):
            indices = []
            
            # Opzionalmente consuma "all" / "tutti" (per "sum all elements")
            self.match(TokenType.ALL)  # Consuma opzionalmente
            
            # Opzionalmente consuma "the" / "gli"/"le" (per "sum all the elements" / "somma tutti gli elementi")
            self.match(TokenType.THE)  # Consuma opzionalmente
            
            # Check if we have "elements" or specific "element" indices
            if self.match(TokenType.ELEMENTS):
                # sum elements of array
                self.consume(TokenType.OF, "Expected 'of' or 'di'")
                array_token = self.consume(TokenType.IDENTIFIER, "Expected array name")
                return ArraySum(array_token.lexeme, None, line, col)  # None = all elements
            
            elif self.match(TokenType.ELEMENT):
                # sum element 0 and element 1 of array
                # Parse first element index
                indices.append(self.parse_expression())
                
                # Parse additional elements: "and element X and element Y ..."
                while self.match(TokenType.AND):
                    self.consume(TokenType.ELEMENT, "Expected 'element' or 'elemento'")
                    indices.append(self.parse_expression())
                
                self.consume(TokenType.OF, "Expected 'of' or 'di'")
                array_token = self.consume(TokenType.IDENTIFIER, "Expected array name")
                return ArraySum(array_token.lexeme, indices, line, col)
            
            else:
                raise ParseError("Expected 'elements' or 'element' after 'sum'", self.peek())
        
        # Literals
        if self.match(TokenType.INTEGER):
            value = self.previous().literal
            return Literal(value, Type.INT, line, col)
        
        if self.match(TokenType.FLOAT):
            value = self.previous().literal
            return Literal(value, Type.FLOAT, line, col)
        
        if self.match(TokenType.STRING):
            value = self.previous().literal
            return Literal(value, Type.STRING, line, col)
        
        if self.match(TokenType.TRUE, TokenType.FALSE):
            value = self.previous().literal
            return Literal(value, Type.BOOLEAN, line, col)
        
        # Grouped expression
        if self.match(TokenType.LPAREN):
            expr = self.parse_expression()
            self.consume(TokenType.RPAREN, "Expected ')' after expression")
            return expr
        
        # Identifier (variable, function call, or array access)
        if self.match(TokenType.IDENTIFIER):
            name = self.previous().lexeme
            
            # Function call
            if self.match(TokenType.LPAREN):
                arguments = []
                
                if not self.check(TokenType.RPAREN):
                    arguments.append(self.parse_expression())
                    while self.match(TokenType.COMMA):
                        arguments.append(self.parse_expression())
                
                self.consume(TokenType.RPAREN, "Expected ')' after arguments")
                return FunctionCall(name, arguments, line, col)
            
            # Array access
            if self.match(TokenType.LBRACKET):
                index = self.parse_expression()
                self.consume(TokenType.RBRACKET, "Expected ']' after index")
                return ArrayAccess(name, index, line, col)
            
            # Variable reference
            return VariableReference(name, line, col)
        
        raise ParseError(f"Unexpected token: {self.peek().type}", self.peek())
    
    # ========================================================================
    # Utility methods
    # ========================================================================
    
    def match(self, *types: TokenType) -> bool:
        """Consuma il token corrente se corrisponde a uno dei tipi"""
        for token_type in types:
            if self.check(token_type):
                self.advance()
                return True
        return False
    
    def check(self, token_type: TokenType) -> bool:
        """Verifica il tipo del token corrente senza consumarlo"""
        if self.is_at_end():
            return False
        return self.peek().type == token_type
    
    def check_keyword_text(self, keywords: list) -> bool:
        """Verifica se il token corrente è un identifier con uno dei lessemi specificati"""
        if self.is_at_end():
            return False
        token = self.peek()
        return token.type == TokenType.IDENTIFIER and token.lexeme in keywords
    
    def advance(self) -> Token:
        """Consuma e restituisce il token corrente"""
        if not self.is_at_end():
            self.current += 1
        return self.previous()
    
    def is_at_end(self) -> bool:
        """Verifica se siamo alla fine dei token"""
        return self.peek().type == TokenType.EOF
    
    def peek(self) -> Token:
        """Restituisce il token corrente senza consumarlo"""
        return self.tokens[self.current]
    
    def peek_ahead(self, n: int) -> Optional[Token]:
        """Lookahead di n token"""
        if self.current + n < len(self.tokens):
            return self.tokens[self.current + n]
        return None
    
    def previous(self) -> Token:
        """Restituisce il token precedente"""
        return self.tokens[self.current - 1]
    
    def consume(self, token_type: TokenType, message: str) -> Token:
        """Consuma un token del tipo specificato o solleva errore"""
        if self.check(token_type):
            return self.advance()
        
        raise ParseError(message, self.peek())
    
    def token_type_to_type(self, token_type: TokenType) -> Type:
        """Converte TokenType in Type enum"""
        mapping = {
            TokenType.INT: Type.INT,
            TokenType.FLOAT_TYPE: Type.FLOAT,
            TokenType.STRING_TYPE: Type.STRING,
            TokenType.BOOLEAN: Type.BOOLEAN,
            TokenType.ARRAY: Type.ARRAY,
        }
        return mapping.get(token_type, Type.VOID)


def parse(tokens: List[Token]) -> Program:
    """
    Utility function per parsare una lista di token.
    
    Args:
        tokens: Lista di token dal lexer
        
    Returns:
        AST del programma
        
    Raises:
        ParseError: Se si verifica un errore di parsing
    """
    parser = Parser(tokens)
    return parser.parse()
