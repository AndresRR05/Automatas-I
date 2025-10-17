from antlr4 import *
from ArithmeticLexer import ArithmeticLexer
from ArithmeticParser import ArithmeticParser
from EvalVisitor import EvalVisitor

def evaluate_expression(expr: str):
    # Crear el flujo de entrada
    input_stream = InputStream(expr)
    # Lexer
    lexer = ArithmeticLexer(input_stream)
    token_stream = CommonTokenStream(lexer)
    # Parser
    parser = ArithmeticParser(token_stream)
    tree = parser.expr()
    
    visitor = EvalVisitor()
    # Mostrar arbol sintactico
    print(f"Entrada:{expr}")
    print(tree.toStringTree(recog=parser))
    result = visitor.visit(tree)
    return result

# Aquí usamos prompt (input) para que el usuario escriba la expresión
if __name__ == "__main__":
    expr = input("Escribe una expresión aritmética: ")
    evaluate_expression(expr)

try:
    resultado = evaluate_expression(expr)
    print(f"Resultado: {resultado}")
except Exception as ex:
    print(f"Error al evaluar la expresión: {ex}")

# # Ejemplos
# examples = ["3+5", "7-4", "2*3", "8/2", "9/0"]
# for e in examples:
    #try:
         #print(f"{e} = {evaluate_expression(e)}")
    #except Exception as ex:
        #print(f"{e} -> {ex}")