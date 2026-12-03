grammar query_grammar;

prog : stmt* '<EOF>'? EOF ;
stmt : bind | add | remove | declare ;

declare : 'let' VAR 'is' 'graph' ;
bind    : 'let' VAR '=' expr ;
remove  : 'remove' ('vertex' | 'edge' | 'vertices') expr 'from' VAR ;
add     : 'add' ('vertex' | 'edge') expr 'to' VAR ;

expr      : NUM | edge_expr | set_expr | regexp | select ;
set_expr  : '[' expr (',' expr)* ']' ;
edge_expr : '(' expr ',' expr ',' expr ')' ;

regexp
    : CHAR
    | VAR
    | '(' regexp ')'
    | regexp '^' repeat_range
    | regexp '.' regexp
    | regexp '&' regexp
    | regexp '|' regexp
    ;

repeat_range : '[' NUM '..' NUM? ']' ;

select
    : v_filter? v_filter? 'return' VAR (',' VAR)?
      'where' VAR 'reachable' 'from' VAR 'in' VAR 'by' expr
    ;
v_filter : 'for' VAR 'in' expr ;

VAR  : [a-z] [a-z0-9]* ;
NUM  : '0' | [1-9] [0-9]* ;
CHAR : '"' [a-z] '"' ;
WS   : [ \t\r\n]+ -> channel(HIDDEN) ;
