# Generated from Calc.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .CalcParser import CalcParser
else:
    from CalcParser import CalcParser

# This class defines a complete generic visitor for a parse tree produced by CalcParser.

class CalcVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by CalcParser#prog.
    def visitProg(self, ctx:CalcParser.ProgContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcParser#Assign.
    def visitAssign(self, ctx:CalcParser.AssignContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcParser#PrintExpr.
    def visitPrintExpr(self, ctx:CalcParser.PrintExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcParser#Blank.
    def visitBlank(self, ctx:CalcParser.BlankContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcParser#Abs.
    def visitAbs(self, ctx:CalcParser.AbsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcParser#Number.
    def visitNumber(self, ctx:CalcParser.NumberContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcParser#MulDiv.
    def visitMulDiv(self, ctx:CalcParser.MulDivContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcParser#AddSub.
    def visitAddSub(self, ctx:CalcParser.AddSubContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcParser#Parens.
    def visitParens(self, ctx:CalcParser.ParensContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcParser#Sqrt.
    def visitSqrt(self, ctx:CalcParser.SqrtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcParser#UnaryMinus.
    def visitUnaryMinus(self, ctx:CalcParser.UnaryMinusContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcParser#Id.
    def visitId(self, ctx:CalcParser.IdContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcParser#Power.
    def visitPower(self, ctx:CalcParser.PowerContext):
        return self.visitChildren(ctx)



del CalcParser