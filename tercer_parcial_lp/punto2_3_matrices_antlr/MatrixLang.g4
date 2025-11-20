grammar MatrixLang;

// --------- Parser rules ---------

program
    : 'PROGRAM'? ID? stmt* 'END'? EOF
    ;

stmt
    : matrixDecl ';'
    | assign ';'
    | printStmt ';'
    ;

matrixDecl
    : 'MATRIX' ID dimSpec? '=' matrixLiteral        #matrixDeclWithValue
    | 'MATRIX' ID dimSpec?                          #matrixDeclEmpty
    ;

dimSpec
    : '[' INT ',' INT ']'
    ;

assign
    : ID '=' expr
    ;

printStmt
    : 'PRINT' ID
    ;

expr
    : expr '*' expr              #mulExpr        // producto punto / multiplicación
    | ID                         #idExpr
    | matrixLiteral              #matrixLiteralExpr
    | INT                        #intLiteralExpr
    | '(' expr ')'               #parExpr
    ;

matrixLiteral
    : '[' row (',' row)* ']'
    ;

row
    : '[' expr (',' expr)* ']'
    ;

// --------- Lexer rules ---------

MATRIX  : 'MATRIX';
PRINT   : 'PRINT';
PROGRAM : 'PROGRAM';
END     : 'END';

ID      : [a-zA-Z_][a-zA-Z_0-9]*;
INT     : [0-9]+;

// Símbolos
LBRACK  : '[';
RBRACK  : ']';
LPAREN  : '(';
RPAREN  : ')';
COMMA   : ',';
SEMI    : ';';
MUL     : '*';
ASSIGN  : '=';

// Espacios en blanco y comentarios
WS      : [ \t\r\n]+ -> skip;
LINE_COMMENT
        : '//' ~[\r\n]* -> skip;
