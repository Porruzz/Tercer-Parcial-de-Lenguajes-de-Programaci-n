# Generated from MatrixLang.g4 by ANTLR 4.9.2
from antlr4 import *
if __name__ is not None and "." in __name__:
    from .MatrixLangParser import MatrixLangParser
else:
    from MatrixLangParser import MatrixLangParser

# This class defines a complete listener for a parse tree produced by MatrixLangParser.
class MatrixLangListener(ParseTreeListener):

    # Enter a parse tree produced by MatrixLangParser#program.
    def enterProgram(self, ctx:MatrixLangParser.ProgramContext):
        pass

    # Exit a parse tree produced by MatrixLangParser#program.
    def exitProgram(self, ctx:MatrixLangParser.ProgramContext):
        pass


    # Enter a parse tree produced by MatrixLangParser#stmt.
    def enterStmt(self, ctx:MatrixLangParser.StmtContext):
        pass

    # Exit a parse tree produced by MatrixLangParser#stmt.
    def exitStmt(self, ctx:MatrixLangParser.StmtContext):
        pass


    # Enter a parse tree produced by MatrixLangParser#matrixDeclWithValue.
    def enterMatrixDeclWithValue(self, ctx:MatrixLangParser.MatrixDeclWithValueContext):
        pass

    # Exit a parse tree produced by MatrixLangParser#matrixDeclWithValue.
    def exitMatrixDeclWithValue(self, ctx:MatrixLangParser.MatrixDeclWithValueContext):
        pass


    # Enter a parse tree produced by MatrixLangParser#matrixDeclEmpty.
    def enterMatrixDeclEmpty(self, ctx:MatrixLangParser.MatrixDeclEmptyContext):
        pass

    # Exit a parse tree produced by MatrixLangParser#matrixDeclEmpty.
    def exitMatrixDeclEmpty(self, ctx:MatrixLangParser.MatrixDeclEmptyContext):
        pass


    # Enter a parse tree produced by MatrixLangParser#dimSpec.
    def enterDimSpec(self, ctx:MatrixLangParser.DimSpecContext):
        pass

    # Exit a parse tree produced by MatrixLangParser#dimSpec.
    def exitDimSpec(self, ctx:MatrixLangParser.DimSpecContext):
        pass


    # Enter a parse tree produced by MatrixLangParser#assign.
    def enterAssign(self, ctx:MatrixLangParser.AssignContext):
        pass

    # Exit a parse tree produced by MatrixLangParser#assign.
    def exitAssign(self, ctx:MatrixLangParser.AssignContext):
        pass


    # Enter a parse tree produced by MatrixLangParser#printStmt.
    def enterPrintStmt(self, ctx:MatrixLangParser.PrintStmtContext):
        pass

    # Exit a parse tree produced by MatrixLangParser#printStmt.
    def exitPrintStmt(self, ctx:MatrixLangParser.PrintStmtContext):
        pass


    # Enter a parse tree produced by MatrixLangParser#parExpr.
    def enterParExpr(self, ctx:MatrixLangParser.ParExprContext):
        pass

    # Exit a parse tree produced by MatrixLangParser#parExpr.
    def exitParExpr(self, ctx:MatrixLangParser.ParExprContext):
        pass


    # Enter a parse tree produced by MatrixLangParser#intLiteralExpr.
    def enterIntLiteralExpr(self, ctx:MatrixLangParser.IntLiteralExprContext):
        pass

    # Exit a parse tree produced by MatrixLangParser#intLiteralExpr.
    def exitIntLiteralExpr(self, ctx:MatrixLangParser.IntLiteralExprContext):
        pass


    # Enter a parse tree produced by MatrixLangParser#mulExpr.
    def enterMulExpr(self, ctx:MatrixLangParser.MulExprContext):
        pass

    # Exit a parse tree produced by MatrixLangParser#mulExpr.
    def exitMulExpr(self, ctx:MatrixLangParser.MulExprContext):
        pass


    # Enter a parse tree produced by MatrixLangParser#matrixLiteralExpr.
    def enterMatrixLiteralExpr(self, ctx:MatrixLangParser.MatrixLiteralExprContext):
        pass

    # Exit a parse tree produced by MatrixLangParser#matrixLiteralExpr.
    def exitMatrixLiteralExpr(self, ctx:MatrixLangParser.MatrixLiteralExprContext):
        pass


    # Enter a parse tree produced by MatrixLangParser#idExpr.
    def enterIdExpr(self, ctx:MatrixLangParser.IdExprContext):
        pass

    # Exit a parse tree produced by MatrixLangParser#idExpr.
    def exitIdExpr(self, ctx:MatrixLangParser.IdExprContext):
        pass


    # Enter a parse tree produced by MatrixLangParser#matrixLiteral.
    def enterMatrixLiteral(self, ctx:MatrixLangParser.MatrixLiteralContext):
        pass

    # Exit a parse tree produced by MatrixLangParser#matrixLiteral.
    def exitMatrixLiteral(self, ctx:MatrixLangParser.MatrixLiteralContext):
        pass


    # Enter a parse tree produced by MatrixLangParser#row.
    def enterRow(self, ctx:MatrixLangParser.RowContext):
        pass

    # Exit a parse tree produced by MatrixLangParser#row.
    def exitRow(self, ctx:MatrixLangParser.RowContext):
        pass



del MatrixLangParser