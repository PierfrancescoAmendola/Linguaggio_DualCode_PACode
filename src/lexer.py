"""
DualCode Lexer (Tokenizer)
Converte il codice sorgente in una sequenza di token.
Normalizza automaticamente keyword italiane e inglesi nello stesso token.
"""

from typing import List, Optional
from tokens import Token, TokenType, get_keyword_type


class LexerError(Exception):
    """Eccezione per errori lessicali"""
    def __init__(self, message: str, line: int, column: int):
        super().__init__(f"Errore lessicale alla riga {line}, colonna {column}: {message}")
        self.line = line
        self.column = column


class Lexer:
    """
    Lexer per DualCode con supporto bilingue italiano/inglese.
    
    Il lexer normalizza automaticamente le keyword:
    - 'declare' e 'dichiara' → TokenType.DECLARE
    - 'if' e 'se' → TokenType.IF
    - etc.
    
    Il parser riceve quindi token già normalizzati e non deve preoccuparsi
    della lingua utilizzata.
    """
    
    def __init__(self, source: str):
        self.source = source
        self.tokens: List[Token] = []
        self.start = 0      # Inizio del lexeme corrente
        self.current = 0    # Carattere corrente
        self.line = 1       # Riga corrente (1-indexed)
        self.column = 1     # Colonna corrente (1-indexed)
        self.line_start = 0 # Posizione di inizio riga
    
    def tokenize(self) -> List[Token]:
        """
        Tokenizza l'intero sorgente e restituisce la lista di token.
        """
        while not self.is_at_end():
            self.start = self.current
            self.scan_token()
        
        # Aggiungi EOF token
        self.tokens.append(Token(
            TokenType.EOF,
            '',
            None,
            self.line,
            self.column
        ))
        
        return self.tokens
    
    def scan_token(self):
        """Scansiona il prossimo token"""
        c = self.advance()
        
        # Whitespace
        if c in ' \r\t':
            return
        
        # Newline
        if c == '\n':
            self.line += 1
            self.line_start = self.current
            self.column = 1
            return
        
        # Single-character tokens
        if c == '(':
            self.add_token(TokenType.LPAREN)
        elif c == ')':
            self.add_token(TokenType.RPAREN)
        elif c == '{':
            self.add_token(TokenType.LBRACE)
        elif c == '}':
            self.add_token(TokenType.RBRACE)
        elif c == '[':
            self.add_token(TokenType.LBRACKET)
        elif c == ']':
            self.add_token(TokenType.RBRACKET)
        elif c == ',':
            self.add_token(TokenType.COMMA)
        elif c == ':':
            self.add_token(TokenType.COLON)
        elif c == ';':
            self.add_token(TokenType.SEMICOLON)
        elif c == '.':
            self.add_token(TokenType.DOT)
        elif c == '+':
            self.add_token(TokenType.PLUS)
        elif c == '-':
            self.add_token(TokenType.MINUS)
        elif c == '*':
            self.add_token(TokenType.MULTIPLY)
        
        # Two-character tokens o single
        elif c == '/':
            if self.match('/'):
                # Commento su singola riga
                self.line_comment()
            elif self.match('*'):
                # Commento multi-riga
                self.block_comment()
            else:
                self.add_token(TokenType.DIVIDE)
        
        elif c == '=':
            if self.match('='):
                self.add_token(TokenType.EQUAL)
            else:
                self.add_token(TokenType.ASSIGN)
        
        elif c == '!':
            if self.match('='):
                self.add_token(TokenType.NOT_EQUAL)
            else:
                self.add_token(TokenType.BANG)
        
        elif c == '>':
            if self.match('='):
                self.add_token(TokenType.GREATER_EQUAL)
            else:
                self.add_token(TokenType.GREATER_THAN)
        
        elif c == '<':
            if self.match('='):
                self.add_token(TokenType.LESS_EQUAL)
            else:
                self.add_token(TokenType.LESS_THAN)
        
        # String literals
        elif c == '"':
            self.string()
        
        # Numbers
        elif c.isdigit():
            self.number()
        
        # Identifiers e keywords
        elif c.isalpha() or c == '_':
            self.identifier()
        
        else:
            raise LexerError(
                f"Carattere inaspettato: '{c}'",
                self.line,
                self.get_column()
            )
    
    def identifier(self):
        """
        Scansiona un identificatore o una keyword.
        Le keyword bilingue vengono normalizzate automaticamente.
        """
        start_pos = self.start
        
        while self.peek().isalnum() or self.peek() == '_':
            self.advance()
        
        text = self.source[self.start:self.current]
        
        # Controllo speciale per bash_code blocks: se "bash_code" o "codice_bash" è seguito da ":", 
        # leggi tutto fino a "end_bash" o "fine_bash" come raw bash text
        if text in ("bash_code", "codice_bash"):
            # Salva la posizione di inizio
            saved_pos = self.current
            
            # Salta whitespace per cercare ':'
            temp_pos = self.current
            while temp_pos < len(self.source) and self.source[temp_pos] in ' \t\r':
                temp_pos += 1
            
            # Check se c'è ':'
            if temp_pos < len(self.source) and self.source[temp_pos] == ':':
                # Questa è una bash_code block! Chiama bash_code_block()
                self.bash_code_block()
                return
        
        # Controllo speciale per bash blocks: se "bash" è seguito da ":", 
        # gestiscilo come bash block
        if text == "bash":
            # Salva posizione corrente
            saved_pos = self.current
            saved_line = self.line
            saved_col = self.column
            
            # Salta whitespace per cercare ':'
            temp_pos = self.current
            while temp_pos < len(self.source) and self.source[temp_pos] in ' \t\r':
                temp_pos += 1
            
            # Check se c'è newline (in quel caso non è bash block)
            if temp_pos < len(self.source) and self.source[temp_pos] == '\n':
                # Non è bash block, trattalo normalmente
                pass
            # Check se c'è ':'
            elif temp_pos < len(self.source) and self.source[temp_pos] == ':':
                # Questo è un bash block! Chiama bash_block()
                self.bash_block()
                return
        
        # Verifica se è una keyword (IT o EN)
        token_type = get_keyword_type(text)
        
        if token_type is not None:
            # È una keyword - aggiungi con tipo normalizzato
            # Ma mantieni il lexeme originale per debug
            if token_type in (TokenType.TRUE, TokenType.FALSE):
                # Boolean literals hanno valore
                literal = (token_type == TokenType.TRUE)
                self.add_token(token_type, literal)
            else:
                self.add_token(token_type)
        else:
            # È un identificatore
            self.add_token(TokenType.IDENTIFIER)
    
    def bash_block(self):
        """
        Legge un intero blocco bash come raw text e crea un token speciale.
        Assume che siamo posizionati DOPO 'bash' e prima di ':'
        La posizione è: bash<current> : { code }
        """
        # Aggiungi token BASH per la keyword già scansionata
        self.add_token(TokenType.BASH)
        
        # Ora siamo appena dopo 'bash', avanza per consumare ':'
        while not self.is_at_end() and self.peek() in ' \t\r':
            self.advance()
        
        # Consumiamo ':'
        if self.peek() == ':':
            self.start = self.current
            self.advance()
            self.add_token(TokenType.COLON)
        
        # Salta whitespace
        while not self.is_at_end() and self.peek() in ' \t\r\n':
            if self.peek() == '\n':
                self.line += 1
                self.line_start = self.current + 1
                self.column = 0
            self.advance()
        
        # Consumiamo '{'
        if self.peek() == '{':
            self.start = self.current
            self.advance()
            self.add_token(TokenType.LBRACE)
        
        # Ora leggiamo tutto fino al '}' corrispondente come RAW text
        bash_code_start = self.current
        brace_depth = 1
        
        while brace_depth > 0 and not self.is_at_end():
            c = self.peek()
            
            if c == '{':
                brace_depth += 1
            elif c == '}':
                brace_depth -= 1
                if brace_depth == 0:
                    # Trovato la chiusura, non consumare '}'
                    break
            elif c == '\n':
                self.line += 1
                self.line_start = self.current + 1
                self.column = 0
            
            self.advance()
        
        # Estrai il codice bash
        bash_code = self.source[bash_code_start:self.current]
        
        # Crea un token speciale di tipo STRING con il codice bash
        # Lo trattiamo come STRING literal così il parser può leggerlo facilmente
        self.start = bash_code_start
        self.add_token(TokenType.STRING, bash_code)
        
        # Consumiamo '}'
        if self.peek() == '}':
            self.start = self.current
            self.advance()
            self.add_token(TokenType.RBRACE)
    
    def bash_code_block(self):
        """
        Legge un intero blocco bash_code: ... end_bash come raw text bash.
        Non tokenizza il contenuto, lo preserva così com'è per permettere
        tutta la sintassi bash (pipes, flags con -, etc).
        Assume che siamo posizionati DOPO 'bash_code' e prima di ':'
        """
        # Aggiungi token BASH_CODE per la keyword già scansionata
        self.add_token(TokenType.BASH_CODE)
        
        # Ora siamo appena dopo 'bash_code', avanza per consumare ':'
        while not self.is_at_end() and self.peek() in ' \t\r':
            self.advance()
        
        # Consumiamo ':'
        if self.peek() == ':':
            self.start = self.current
            self.advance()
            self.add_token(TokenType.COLON)
        
        # Salta whitespace e newline dopo ':'
        while not self.is_at_end() and self.peek() in ' \t\r\n':
            if self.peek() == '\n':
                self.line += 1
                self.line_start = self.current + 1
                self.column = 0
            self.advance()
        
        # Adesso leggiamo tutto fino a "end_bash" o "fine_bash" come RAW text
        # Preserviamo COMPLETAMENTE la sintassi bash (pipes, flags, etc.)
        bash_code_start = self.current
        
        while not self.is_at_end():
            # Cerca se la prossima parola è "end_bash" o "fine_bash"
            # Controllo se siamo all'inizio di una parola
            if self.peek().isalpha() or self.peek() == '_':
                # Potrebbe essere "end_bash" o "fine_bash"
                word_start = self.current
                word = ""
                while not self.is_at_end() and (self.peek().isalnum() or self.peek() == '_'):
                    word += self.peek()
                    self.advance()
                
                if word in ("end_bash", "fine_bash"):
                    # Trovato! Non consumare le lettere che abbiamo letto
                    # Torna indietro al word_start
                    self.current = word_start
                    break
            
            # Non è end_bash, continua a leggere
            c = self.peek()
            if c == '\n':
                self.line += 1
                self.line_start = self.current + 1
                self.column = 0
            
            self.advance()
        
        # Estrai il codice bash RAW
        bash_code = self.source[bash_code_start:self.current]
        
        # Crea un token BASH_CODE_CONTENT con il codice bash preservato
        self.start = bash_code_start
        # Usiamo STRING come tipo per mantenere compatibilità, con il codice bash come literal
        self.add_token(TokenType.STRING, bash_code)
        
        # Adesso consuma "end_bash" o "fine_bash"
        # Scansiona la keyword normalmente
        self.start = self.current
        while not self.is_at_end() and (self.peek().isalnum() or self.peek() == '_'):
            self.advance()
        
        end_keyword = self.source[self.start:self.current]
        
        if end_keyword in ("end_bash", "fine_bash"):
            # Tokenizza como END_BASH
            self.add_token(TokenType.END_BASH)
        else:
            # Errore: dovremmo trovare end_bash o fine_bash
            raise LexerError(
                f"Expected 'end_bash' or 'fine_bash' to close bash code block, got '{end_keyword}'",
                self.line,
                self.get_column()
            )
    
    def number(self):
        """Scansiona un numero (int o float)"""
        while self.peek().isdigit():
            self.advance()
        
        # Verifica se è un float (con punto decimale)
        if self.peek() == '.' and self.peek_next().isdigit():
            # Consuma il '.'
            self.advance()
            
            while self.peek().isdigit():
                self.advance()
            
            # Float
            value = float(self.source[self.start:self.current])
            self.add_token(TokenType.FLOAT, value)
        else:
            # Integer
            value = int(self.source[self.start:self.current])
            self.add_token(TokenType.INTEGER, value)
    
    def string(self):
        """Scansiona una stringa tra doppi apici"""
        while self.peek() != '"' and not self.is_at_end():
            if self.peek() == '\n':
                self.line += 1
                self.line_start = self.current + 1
                self.column = 0
            self.advance()
        
        if self.is_at_end():
            raise LexerError(
                "Stringa non terminata",
                self.line,
                self.get_column()
            )
        
        # Consuma il " finale
        self.advance()
        
        # Estrae il valore della stringa (senza le virgolette)
        value = self.source[self.start + 1:self.current - 1]
        
        # Gestione escape sequences base
        value = value.replace('\\n', '\n')
        value = value.replace('\\t', '\t')
        value = value.replace('\\\\', '\\')
        value = value.replace('\\"', '"')
        
        self.add_token(TokenType.STRING, value)
    
    def line_comment(self):
        """Scansiona un commento su singola riga (//)"""
        while self.peek() != '\n' and not self.is_at_end():
            self.advance()
        # I commenti vengono ignorati, non generano token
    
    def block_comment(self):
        """Scansiona un commento multi-riga (/* */)"""
        while not self.is_at_end():
            if self.peek() == '*' and self.peek_next() == '/':
                # Fine commento
                self.advance()  # *
                self.advance()  # /
                return
            
            if self.peek() == '\n':
                self.line += 1
                self.line_start = self.current + 1
                self.column = 0
            
            self.advance()
        
        raise LexerError(
            "Commento multi-riga non terminato",
            self.line,
            self.get_column()
        )
    
    # Utility methods
    
    def advance(self) -> str:
        """Consuma e restituisce il carattere corrente"""
        if self.is_at_end():
            return '\0'
        c = self.source[self.current]
        self.current += 1
        self.column += 1
        return c
    
    def match(self, expected: str) -> bool:
        """Consuma il carattere corrente se corrisponde a quello atteso"""
        if self.is_at_end():
            return False
        if self.source[self.current] != expected:
            return False
        
        self.current += 1
        self.column += 1
        return True
    
    def peek(self) -> str:
        """Restituisce il carattere corrente senza consumarlo"""
        if self.is_at_end():
            return '\0'
        return self.source[self.current]
    
    def peek_next(self) -> str:
        """Restituisce il prossimo carattere senza consumarlo"""
        if self.current + 1 >= len(self.source):
            return '\0'
        return self.source[self.current + 1]
    
    def is_at_end(self) -> bool:
        """Verifica se abbiamo raggiunto la fine del sorgente"""
        return self.current >= len(self.source)
    
    def add_token(self, token_type: TokenType, literal=None):
        """Aggiunge un token alla lista"""
        lexeme = self.source[self.start:self.current]
        col = self.start - self.line_start + 1
        
        token = Token(
            token_type,
            lexeme,
            literal,
            self.line,
            col
        )
        self.tokens.append(token)
    
    def get_column(self) -> int:
        """Calcola la colonna corrente"""
        return self.current - self.line_start + 1


def tokenize(source: str) -> List[Token]:
    """
    Funzione di utilità per tokenizzare codice sorgente.
    
    Args:
        source: Codice sorgente DualCode
        
    Returns:
        Lista di token
        
    Raises:
        LexerError: Se si verifica un errore lessicale
    """
    lexer = Lexer(source)
    return lexer.tokenize()


# Test del lexer
if __name__ == '__main__':
    # Test bilingue
    test_code = '''
    // Commento inglese
    declare int x = 5
    
    /* Commento
       multiriga */
    dichiara intero y = 10
    
    if x is greater than y then:
    {
        show "x è maggiore"
    }
    altrimenti:
    {
        mostra "y è maggiore"
    }
    '''
    
    try:
        tokens = tokenize(test_code)
        print("=== Tokens ===")
        for token in tokens:
            print(token)
    except LexerError as e:
        print(f"Errore: {e}")
