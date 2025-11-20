# Generated from MatrixLang.g4 by ANTLR 4.9.2
from antlr4 import *
if __name__ is not None and "." in __name__:
    from .MatrixLangParser import MatrixLangParser
else:
    from MatrixLangParser import MatrixLangParser

# This class defines a complete generic visitor for a parse tree produced by MatrixLangParser.

class MatrixLangVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by MatrixLangParser#program.
    def visitProgram(self, ctx:MatrixLangParser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatrixLangParser#stmt.
    def visitStmt(self, ctx:MatrixLangParser.StmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatrixLangParser#matrixDeclWithValue.
    def visitMatrixDeclWithValue(self, ctx:MatrixLangParser.MatrixDeclWithValueContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatrixLangParser#matrixDeclEmpty.
    def visitMatrixDeclEmpty(self, ctx:MatrixLangParser.MatrixDeclEmptyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatrixLangParser#dimSpec.
    def visitDimSpec(self, ctx:MatrixLangParser.DimSpecContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatrixLangParser#assign.
    def visitAssign(self, ctx:MatrixLangParser.AssignContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatrixLangParser#printStmt.
    def visitPrintStmt(self, ctx:MatrixLangParser.PrintStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatrixLangParser#parExpr.
    def visitParExpr(self, ctx:MatrixLangParser.ParExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatrixLangParser#intLiteralExpr.
    def visitIntLiteralExpr(self, ctx:MatrixLangParser.IntLiteralExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatrixLangParser#mulExpr.
    def visitMulExpr(self, ctx:MatrixLangParser.MulExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatrixLangParser#matrixLiteralExpr.
    def visitMatrixLiteralExpr(self, ctx:MatrixLangParser.MatrixLiteralExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatrixLangParser#idExpr.
    def visitIdExpr(self, ctx:MatrixLangParser.IdExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatrixLangParser#matrixLiteral.
    def visitMatrixLiteral(self, ctx:MatrixLangParser.MatrixLiteralContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MatrixLangParser#row.
    def visitRow(self, ctx:MatrixLangParser.RowContext):
        return self.visitChildren(ctx)



del MatrixLangParser