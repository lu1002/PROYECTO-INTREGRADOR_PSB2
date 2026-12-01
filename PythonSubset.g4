grammar PythonSubset;

program
    : statement* EOF
    ;

statement
    : printStmt
    | ifStmt
    | whileStmt
    | assignStmt
    ;

printStmt
    : PRINT '(' expr ')'
    ;

ifStmt
    : IF expr ':' block (ELIF expr ':' block)* (ELSE ':' block)?
    ;

whileStmt
    : WHILE expr ':' block
    ;

assignStmt
    : IDENTIFIER '=' expr
    ;

block
    : statement
    | '{' statement* '}'
    ;

expr
    : expr (OR | AND) expr                  # LogicalExpr
    | expr (EQ | NE | LT | LE | GT | GE) expr # CompExpr
    | expr (PLUS | MINUS) expr              # AddSubExpr
    | expr (TIMES | DIVIDE | MOD) expr      # MultDivExpr
    | NOT expr                              # NotExpr
    | '(' expr ')'                          # ParenExpr
    | IDENTIFIER                            # IdExpr
    | NUMBER                                # NumExpr
    | STRING                                # StringExpr
    | TRUE                                  # BoolExpr
    | FALSE                                 # BoolExpr
    | NONE                                  # NoneExpr
    ;

// --- TOKENS LÉXICOS ---
PRINT  : 'print' ;
IF     : 'if' ;
ELIF   : 'elif' ;
ELSE   : 'else' ;
WHILE  : 'while' ;
TRUE   : 'True' ;
FALSE  : 'False' ;
NONE   : 'None' ;

AND    : 'and' ;
OR     : 'or' ;
NOT    : 'not' ;

PLUS   : '+' ;
MINUS  : '-' ;
TIMES  : '*' ;
DIVIDE : '/' ;
MOD    : '%' ;

EQ     : '==' ;
NE     : '!=' ;
LE     : '<=' ;
GE     : '>=' ;
LT     : '<' ;
GT     : '>' ;

IDENTIFIER : [a-zA-Z_][a-zA-Z0-9_]* ;
NUMBER     : [0-9]+ ('.' [0-9]+)? ;
STRING     : '"' .*? '"' | '\'' .*? '\'' ;

WS         : [ \t\r\n]+ -> skip ;
COMMENT    : '#' ~[\r\n]* -> skip ;