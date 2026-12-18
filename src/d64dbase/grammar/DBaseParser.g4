parser grammar DBaseParser;

options { tokenVocab=DBaseLexer; }

sourceFile
    : (routineDefinition | classDefinition | topLevelItem NEWLINE* | NEWLINE)* EOF
    ;

// Stage 602: declarations and executable dBASE class methods.
// The productive dBASE-PRG parser is the Python frontend in compiler.py.
classDefinition
    : CLASS IDENTIFIER (OF (CUSTOM | IDENTIFIER))?
      (NEWLINE+ classMemberDefinition)* NEWLINE* ENDCLASS
    ;

classMemberDefinition
    : (PROCEDURE | FUNCTION) IDENTIFIER parameterClause? NEWLINE+
      routineBodyItem*
      RETURN expression? NEWLINE*
    ;

topLevelItem
    : statement
    | ifStatement
    | loopStatement
    | tryStatement
    | throwStatement
    | menuObjectStatement
    | sessionObjectStatement
    | sessionLoginStatement
    | databaseLocalDeclaration
    | databaseObjectStatement
    | databasePropertyStatement
    | databaseMethodStatement
    | appPropertyStatement
    | withStatement
    ;

routineDefinition
    : procedureDefinition
    | functionDefinition
    ;

procedureDefinition
    : PROCEDURE IDENTIFIER parameterClause? NEWLINE+
      routineBodyItem*
      RETURN NEWLINE*
    ;

functionDefinition
    : FUNCTION IDENTIFIER parameterClause? NEWLINE+
      routineBodyItem*
      RETURN expression NEWLINE*
    ;

parameterClause
    : LPAREN (IDENTIFIER (COMMA IDENTIFIER)*)? RPAREN
    ;

routineBodyItem
    : statement NEWLINE+
    | returnStatement NEWLINE+
    | ifStatement NEWLINE*
    | loopStatement NEWLINE*
    | (LOOP | EXIT) NEWLINE+
    | tryStatement NEWLINE*
    | throwStatement NEWLINE*
    ;

ifStatement
    : IF condition NEWLINE+
      ifBodyItem*
      (ELSEIF condition NEWLINE+ ifBodyItem*)*
      (ELSE NEWLINE+ ifBodyItem*)?
      ENDIF
    ;

ifBodyItem
    : statement NEWLINE+
    | returnStatement NEWLINE+
    | ifStatement NEWLINE*
    | loopStatement NEWLINE*
    | (LOOP | EXIT) NEWLINE+
    | tryStatement NEWLINE*
    | throwStatement NEWLINE*
    ;

// Lexical placement of LOOP/EXIT and matching NEXT identifier are
// validated by the productive Python frontend.
loopStatement
    : DO WHILE condition NEWLINE+ routineBodyItem* ENDDO
    | FOR IDENTIFIER EQUAL expression TO expression (STEP expression)? NEWLINE+
      routineBodyItem* (NEXT | ENDFOR) IDENTIFIER?
    ;

tryStatement
    : TRY NEWLINE+ (routineBodyItem)*
      (CATCH LPAREN IDENTIFIER IDENTIFIER RPAREN NEWLINE+ (routineBodyItem)*)*
      (FINALLY NEWLINE+ (routineBodyItem)*)?
      ENDTRY
    ;

throwStatement
    : THROW (NEW IDENTIFIER LPAREN expression? RPAREN | expression)?
    ;

returnStatement
    : RETURN expression?
    ;

condition
    : expression
    ;

comparisonOperator
    : LT | LE | EQUAL | EQEQ | GT | GE | NEANGLE | HASH | NEBANG
    ;

statement
    : (QUESTION | QUESTION2) expression
    | IDENTIFIER EQUAL expression
    | callExpression
    | setStatement
    | CLEAR SCREEN expression?
    ;

setStatement
    : SET FORMAT TO (SCREEN | CONSOLE)
    | SET DEBUG (ON | OFF)
    | SET COLOR TO (STRING_DOUBLE | STRING_SINGLE)
    | SET BORDERCOLOR TO expression
    | SET BACKGROUND TO expression (COMMA expression COMMA expression)?
    ;

// APPLICATION-Properties verwenden normale Ausdruecke. Fuer _app.menuFile
// ist Stage 24 die kanonische Form: _app.menuFile = "menu.mnu"; die alte
// Winkelklammer-Schreibweise ist nicht mehr Teil der Sprache.
// Erste native Klassenstufe: _app und this sind APPLICATION-Objekte.
menuObjectStatement
    : objectPath EQUAL NEW MENU LPAREN objectPath RPAREN
    ;

sessionObjectStatement
    : objectPath EQUAL NEW SESSION LPAREN RPAREN
    ;

sessionLoginStatement
    : IDENTIFIER EQUAL objectPath DOT LOGIN LPAREN expression COMMA expression COMMA expression RPAREN
    ;

databaseLocalDeclaration
    : LOCAL IDENTIFIER AS DATABASE
    ;

databaseObjectStatement
    : objectPath EQUAL NEW DATABASE LPAREN RPAREN
    ;

databasePropertyStatement
    : objectPath DOT (PATH | DATABASENAME | USERNAME | PASSWORD | ACTIVE | ALIAS | SESSION) EQUAL (expression | objectPath)
    ;

databaseMethodStatement
    : objectPath DOT (OPEN | CLOSE | COMMIT) LPAREN RPAREN
    ;

appPropertyStatement
    : objectPath EQUAL expression
    ;

withStatement
    : WITH LPAREN objectPath RPAREN NEWLINE+
      menuPropertyStatement*
      ENDWITH
    ;

menuPropertyStatement
    : IDENTIFIER EQUAL (STRING_DOUBLE | STRING_SINGLE | TRUE | FALSE | callbackReference) NEWLINE+
    ;

callbackReference
    : CLASS SCOPE IDENTIFIER
    ;

objectPath
    : IDENTIFIER (DOT IDENTIFIER)*
    ;

expression
    : logicalOrExpression
    ;

logicalOrExpression
    : logicalXorExpression (LOGIC_OR logicalXorExpression)*
    ;

logicalXorExpression
    : logicalAndExpression (LOGIC_XOR logicalAndExpression)*
    ;

logicalAndExpression
    : logicalNotExpression (LOGIC_AND logicalNotExpression)*
    ;

logicalNotExpression
    : LOGIC_NOT logicalNotExpression
    | comparisonExpression
    ;

comparisonExpression
    : additiveExpression (comparisonOperator additiveExpression)?
    ;

additiveExpression
    : multiplicativeExpression ((PLUS | MINUS) multiplicativeExpression)*
    ;

multiplicativeExpression
    : unaryExpression ((STAR | SLASH) unaryExpression)*
    ;

unaryExpression
    : (PLUS | MINUS) unaryExpression
    | primaryExpression
    ;

primaryExpression
    : DOLLAR LPAREN expression COMMA expression (COMMA expression)? RPAREN
    | BANG LPAREN expression RPAREN
    | NUMBER
    | HEX_NUMBER
    | NULL
    | STRING_DOUBLE
    | STRING_SINGLE
    | callExpression
    | objectPath
    | LPAREN expression RPAREN
    ;

callExpression
    : objectPath LPAREN argumentList? RPAREN
    ;

argumentList
    : expression (COMMA expression)*
    ;
