grammar Expr;

root : expr EOF;

expr : expr MAS expr | expr MENOS expr
    | NUM
    ;

NUM : [0-9]+ ;
MAS : '+' ;
MENOS : '-' ;
WS : [\n]+ -> skip ;