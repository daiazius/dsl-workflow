grammar Workflow;

workflowFile
    : globalVarDecl* workflowDecl+ EOF
    ;

globalVarDecl
    : VAR IDENT ASSIGN stringLiteral
    ;

workflowDecl
    : WORKFLOW IDENT LBRACE stepDecl+ RBRACE
    ;

stepDecl
    : STEP IDENT LBRACE stepStmt* RBRACE
    ;

stepStmt
    : runStmt
    | dependsStmt
    | conditionalStmt
    ;

runStmt
    : RUN stringLiteral
    ;

conditionalStmt
    : ONLY_IF IDENT LBRACE runStmt+ RBRACE
    ;

dependsStmt
    : DEPENDS identList
    ;

identList
    : IDENT (COMMA IDENT)*
    ;

stringLiteral
    : STRING
    ;

WORKFLOW: 'workflow';
STEP: 'step';
RUN: 'run';
DEPENDS: 'depends';
ONLY_IF: 'only_if';
VAR: 'var';

IDENT: [a-zA-Z_] [a-zA-Z0-9_-]*;

STRING
    : '"' (ESC | ~["\\\r\n])* '"'
    ;

fragment ESC
    : '\\\\' ['"\\nrt]
    ;

LBRACE: '{';
RBRACE: '}';
COMMA: ',';
ASSIGN: '=';

WS: [ \t\r\n]+ -> skip;
LINE_COMMENT: '//' ~[\r\n]* -> skip;
BLOCK_COMMENT: '/*' .*? '*/' -> skip;
