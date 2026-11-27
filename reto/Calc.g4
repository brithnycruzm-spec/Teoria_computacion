// Archivo: Calc.g4
grammar Calc;
// Regla inicial: una o más sentencias
prog : stat+ EOF ;
stat : ID '=' expr NEWLINE # Assign
| expr NEWLINE # PrintExpr
| NEWLINE # Blank
;
// Jerarquía de precedencia (de mayor a menor en ANTLR 4):
// 1. Multiplicación y División (*, /)
// 2. Suma y Resta (+, -)
// 3. Átomos y paréntesis
expr
    : '(' expr ')'               # Parens
    | 'sqrt' '(' expr ')'        # Sqrt
    | 'abs' '(' expr ')'         # Abs
    | <assoc=right> expr '^' expr # Power
    | '-' expr                   # UnaryMinus
    | expr op=('*'|'/') expr     # MulDiv
    | expr op=('+'|'-') expr     # AddSub
    | NUMBER                     # Number
    | ID                         # Id
    ;
// Reglas Léxicas (Tokens - Expresiones Regulares)
ID : [a-zA-Z_][a-zA-Z0-9_]* ;
NUMBER : [0-9]+ ('.' [0-9]+)? ;
NEWLINE : '\r'? '\n' ;
WS : [ \t]+ -> skip ;