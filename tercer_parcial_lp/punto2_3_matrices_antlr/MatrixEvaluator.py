from typing import Any, Dict, List

from MatrixLangVisitor import MatrixLangVisitor
from MatrixLangParser import MatrixLangParser


Matrix = List[List[int]]


class RuntimeErrorMatrix(Exception):
    pass


class MatrixEvaluator(MatrixLangVisitor):
    def __init__(self) -> None:
        super().__init__()
        self.env: Dict[str, Matrix] = {}

    # program : 'PROGRAM'? ID? stmt* 'END'? EOF
    def visitProgram(self, ctx: MatrixLangParser.ProgramContext) -> Any:
        for st in ctx.stmt():
            self.visit(st)
        return None

    # matrixDeclWithValue : 'MATRIX' ID dimSpec? '=' matrixLiteral
    def visitMatrixDeclWithValue(self, ctx: MatrixLangParser.MatrixDeclWithValueContext) -> Any:
        name = ctx.ID().getText()
        value = self.visit(ctx.matrixLiteral())
        self.env[name] = value
        return None

    # matrixDeclEmpty : 'MATRIX' ID dimSpec?
    def visitMatrixDeclEmpty(self, ctx: MatrixLangParser.MatrixDeclEmptyContext) -> Any:
        name = ctx.ID().getText()
        # Se inicializa como matriz vacía; se podría usar más adelante
        self.env[name] = []
        return None

    # assign : ID '=' expr
    def visitAssign(self, ctx: MatrixLangParser.AssignContext) -> Any:
        name = ctx.ID().getText()
        value = self.visit(ctx.expr())
        self.env[name] = value
        return None

    # printStmt : 'PRINT' ID
    def visitPrintStmt(self, ctx: MatrixLangParser.PrintStmtContext) -> Any:
        name = ctx.ID().getText()
        if name not in self.env:
            raise RuntimeErrorMatrix(f"Variable no declarada: {name}")
        mat = self.env[name]
        print(f"{name} =")
        for row in mat:
            print("  ", row)
        return None

    # matrixLiteral : '[' row (',' row)* ']'
    def visitMatrixLiteral(self, ctx: MatrixLangParser.MatrixLiteralContext) -> Any:
        rows = []
        for r in ctx.row():
            rows.append(self.visit(r))
        # Verificación simple: todas las filas con la misma longitud
        if len({len(r) for r in rows if len(r) > 0}) > 1:
            raise RuntimeErrorMatrix("Filas con longitudes diferentes en literal de matriz")
        return rows

    # row : '[' expr (',' expr)* ']'
    def visitRow(self, ctx: MatrixLangParser.RowContext) -> Any:
        values = []
        for e in ctx.expr():
            val = self.visit(e)
            # Permitimos que expr dentro de una fila sea entero o matriz 1x1
            if isinstance(val, list):
                # Si es matriz 1x1, tomamos el escalar
                if len(val) == 1 and len(val[0]) == 1:
                    values.append(val[0][0])
                else:
                    raise RuntimeErrorMatrix("Solo se permiten escalares dentro de una fila")
            else:
                values.append(int(val))
        return values

    # mulExpr : expr '*' expr
    def visitMulExpr(self, ctx: MatrixLangParser.MulExprContext) -> Any:
        left = self.visit(ctx.expr(0))
        right = self.visit(ctx.expr(1))
        return self.matrix_mul(left, right)

    # idExpr : ID
    def visitIdExpr(self, ctx: MatrixLangParser.IdExprContext) -> Any:
        name = ctx.ID().getText()
        if name not in self.env:
            raise RuntimeErrorMatrix(f"Variable no declarada: {name}")
        return self.env[name]

    # matrixLiteralExpr : matrixLiteral
    def visitMatrixLiteralExpr(self, ctx: MatrixLangParser.MatrixLiteralExprContext) -> Any:
        return self.visit(ctx.matrixLiteral())

    # intLiteralExpr : INT
    def visitIntLiteralExpr(self, ctx: MatrixLangParser.IntLiteralExprContext) -> Any:
        return int(ctx.INT().getText())

    # parExpr : '(' expr ')'
    def visitParExpr(self, ctx: MatrixLangParser.ParExprContext) -> Any:
        return self.visit(ctx.expr())

    # ----- Operación de producto punto / multiplicación de matrices -----

    def matrix_mul(self, a: Matrix, b: Matrix) -> Matrix:
        if not a or not b:
            raise RuntimeErrorMatrix("No se puede multiplicar matrices vacías")

        filas_a = len(a)
        cols_a = len(a[0])
        filas_b = len(b)
        cols_b = len(b[0])

        if cols_a != filas_b:
            raise RuntimeErrorMatrix(
                f"Dimensiones incompatibles: {filas_a}x{cols_a} * {filas_b}x{cols_b}"
            )

        # Multiplicación clásica: C[i][j] = sum_k A[i][k] * B[k][j]
        resultado: Matrix = [[0 for _ in range(cols_b)] for _ in range(filas_a)]

        for i in range(filas_a):
            for j in range(cols_b):
                s = 0
                for k in range(cols_a):
                    s += a[i][k] * b[k][j]
                resultado[i][j] = s

        return resultado
