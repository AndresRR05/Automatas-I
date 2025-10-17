
from antlr4 import *
from MiniLangLexer import MiniLangLexer
from MiniLangParser import MiniLangParser
from MiniLangVisitorImpl import MiniLangVisitorImpl

def evaluate_expression(input_expr):
    input_stream = InputStream(input_expr)
    lexer = MiniLangLexer(input_stream)
    token_stream = CommonTokenStream(lexer)
    parser = MiniLangParser(token_stream)
    # Si el input es un programa completo, parsea como programa
    if hasattr(parser, 'program'):
        tree = parser.program()
    else:
        tree = parser.expr()
    visitor = MiniLangVisitorImpl()
    result = visitor.visit(tree)
    # Si el resultado es una lista, únelos en líneas
    if isinstance(result, list):
        return '\n'.join(str(x) for x in result)
    return str(result)

if __name__ == "__main__":
    x = int(input("Ingresa numero 1:"))
    y = int(input("Ingresa otro número 2:"))
    z = (x * y) + 10
    print(z)
    x = x + 1
    print(x)
