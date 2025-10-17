# Generated from Arithmetic.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .ArithmeticParser import ArithmeticParser
else:
    from ArithmeticParser import ArithmeticParser

# This class defines a complete generic visitor for a parse tree produced by ArithmeticParser.

class ArithmeticVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by ArithmeticParser#expr.
    def visitExpr(self, ctx:ArithmeticParser.ExprContext):
        return self.visitChildren(ctx)



del ArithmeticParser