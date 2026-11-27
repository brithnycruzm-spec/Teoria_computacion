# Archivo: evaluador.py
import sys
import math
from antlr4 import InputStream, CommonTokenStream
from CalcLexer import CalcLexer
from CalcParser import CalcParser
from CalcVisitor import CalcVisitor


class EvalVisitor(CalcVisitor):
    def __init__(self):
        self.memoria = {}  # Tabla de símbolos para variables

    def visitAssign(self, ctx):
        nombre = ctx.ID().getText()
        valor = self.visit(ctx.expr())
        self.memoria[nombre] = valor
        print(f" [Memoria] {nombre} = {valor}")
        return valor

    def visitPrintExpr(self, ctx):
        valor = self.visit(ctx.expr())
        if valor is not None:
            print(f" => Resultado: {valor}")
        return valor

    def visitNumber(self, ctx):
        return float(ctx.NUMBER().getText())

    def visitId(self, ctx):
        nombre = ctx.ID().getText()
        if nombre in self.memoria:
            return self.memoria[nombre]
        raise NameError(f"Error semántico: variable '{nombre}' no definida.")

    def visitMulDiv(self, ctx):
        izq = self.visit(ctx.expr(0))
        der = self.visit(ctx.expr(1))
        if ctx.op.text == '*':
            return izq * der
        if der == 0:
            print("Error semántico: división por cero. Ojito uu")
            return None
        return izq / der

    def visitAddSub(self, ctx):
        izq = self.visit(ctx.expr(0))
        der = self.visit(ctx.expr(1))
        if ctx.op.text == '+':
            return izq + der
        return izq - der

    def visitParens(self, ctx):
        return self.visit(ctx.expr())

    def visitPower(self, ctx):
        base = self.visit(ctx.expr(0))
        exponente = self.visit(ctx.expr(1))
        return base ** exponente
    
    def visitUnaryMinus(self, ctx):
        return -self.visit(ctx.expr())

    def visitSqrt(self, ctx):
        valor = self.visit(ctx.expr())
        return math.sqrt(valor)

    def visitAbs(self, ctx):
        valor = self.visit(ctx.expr())
        return abs(valor)

    


def ejecutar(codigo_fuente: str):
    flujo_entrada = InputStream(codigo_fuente)
    lexer = CalcLexer(flujo_entrada)
    tokens = CommonTokenStream(lexer)
    parser = CalcParser(tokens)
    arbol = parser.prog()

    visitor = EvalVisitor()
    visitor.visit(arbol)


if __name__ == "__main__":
    programa_prueba = (
        "2 + 3 * 4\n"
        "(2 + 3) * 4\n"
        "10 - 3 - 2\n"
        "x = 5\n"
        "y = x * 2 + 1\n"
        "y / 2\n"    
        "2 ^ 3 ^ 2\n"  # reto caso potenciación (1)
        "-2^2\n"  # reto caso negación (2)
        "-5+3\n"  # reto caso negación  (2)
        "2 * -3\n"  # reto caso negación (2)
        "sqrt(9) + abs(-4)\n"  # reto caso raíz cuadrada y valor absoluto  (3)
        "10/(5-5)\n"  # reto caso división por cero  (4)
    )
    print("=== Ejecutando programa de prueba ===")
    ejecutar(programa_prueba)