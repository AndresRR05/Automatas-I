from antlr4 import*
from ArithmeticLexer import ArithmeticLexer
from ArithmeticParser import ArithmeticParser

def test_expression(input_expr):
    # Crear flujo de entrada
    input_stream=InputStream(input_expr)

    # Lexer
    lexer=ArithmeticLexer(input_stream)
    token_stream=CommonTokenStream(lexer)

    # Parser
    parser=ArithmeticParser(token_stream)
    tree=parser.expr()

    # Mostrar arbol sintactico
    print(f"Entrada:{input_expr}")
    print(tree.toStringTree(recog=parser))
# Aquí usamos prompt (input) para que el usuario escriba la expresión
if __name__ == "__main__":
    expr = input("Escribe una expresión aritmética: ")
    test_expression(expr)