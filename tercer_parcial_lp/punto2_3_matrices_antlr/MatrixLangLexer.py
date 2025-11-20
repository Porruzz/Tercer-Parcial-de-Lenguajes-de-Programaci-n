# Generated from MatrixLang.g4 by ANTLR 4.9.2
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
    from typing import TextIO
else:
    from typing.io import TextIO



def serializedATN():
    with StringIO() as buf:
        buf.write("\3\u608b\ua72a\u8133\ub9ed\u417c\u3be7\u7786\u5964\2\22")
        buf.write("j\b\1\4\2\t\2\4\3\t\3\4\4\t\4\4\5\t\5\4\6\t\6\4\7\t\7")
        buf.write("\4\b\t\b\4\t\t\t\4\n\t\n\4\13\t\13\4\f\t\f\4\r\t\r\4\16")
        buf.write("\t\16\4\17\t\17\4\20\t\20\4\21\t\21\3\2\3\2\3\2\3\2\3")
        buf.write("\2\3\2\3\2\3\3\3\3\3\3\3\3\3\3\3\3\3\4\3\4\3\4\3\4\3\4")
        buf.write("\3\4\3\4\3\4\3\5\3\5\3\5\3\5\3\6\3\6\7\6?\n\6\f\6\16\6")
        buf.write("B\13\6\3\7\6\7E\n\7\r\7\16\7F\3\b\3\b\3\t\3\t\3\n\3\n")
        buf.write("\3\13\3\13\3\f\3\f\3\r\3\r\3\16\3\16\3\17\3\17\3\20\6")
        buf.write("\20Z\n\20\r\20\16\20[\3\20\3\20\3\21\3\21\3\21\3\21\7")
        buf.write("\21d\n\21\f\21\16\21g\13\21\3\21\3\21\2\2\22\3\3\5\4\7")
        buf.write("\5\t\6\13\7\r\b\17\t\21\n\23\13\25\f\27\r\31\16\33\17")
        buf.write("\35\20\37\21!\22\3\2\7\5\2C\\aac|\6\2\62;C\\aac|\3\2\62")
        buf.write(";\5\2\13\f\17\17\"\"\4\2\f\f\17\17\2m\2\3\3\2\2\2\2\5")
        buf.write("\3\2\2\2\2\7\3\2\2\2\2\t\3\2\2\2\2\13\3\2\2\2\2\r\3\2")
        buf.write("\2\2\2\17\3\2\2\2\2\21\3\2\2\2\2\23\3\2\2\2\2\25\3\2\2")
        buf.write("\2\2\27\3\2\2\2\2\31\3\2\2\2\2\33\3\2\2\2\2\35\3\2\2\2")
        buf.write("\2\37\3\2\2\2\2!\3\2\2\2\3#\3\2\2\2\5*\3\2\2\2\7\60\3")
        buf.write("\2\2\2\t8\3\2\2\2\13<\3\2\2\2\rD\3\2\2\2\17H\3\2\2\2\21")
        buf.write("J\3\2\2\2\23L\3\2\2\2\25N\3\2\2\2\27P\3\2\2\2\31R\3\2")
        buf.write("\2\2\33T\3\2\2\2\35V\3\2\2\2\37Y\3\2\2\2!_\3\2\2\2#$\7")
        buf.write("O\2\2$%\7C\2\2%&\7V\2\2&\'\7T\2\2\'(\7K\2\2()\7Z\2\2)")
        buf.write("\4\3\2\2\2*+\7R\2\2+,\7T\2\2,-\7K\2\2-.\7P\2\2./\7V\2")
        buf.write("\2/\6\3\2\2\2\60\61\7R\2\2\61\62\7T\2\2\62\63\7Q\2\2\63")
        buf.write("\64\7I\2\2\64\65\7T\2\2\65\66\7C\2\2\66\67\7O\2\2\67\b")
        buf.write("\3\2\2\289\7G\2\29:\7P\2\2:;\7F\2\2;\n\3\2\2\2<@\t\2\2")
        buf.write("\2=?\t\3\2\2>=\3\2\2\2?B\3\2\2\2@>\3\2\2\2@A\3\2\2\2A")
        buf.write("\f\3\2\2\2B@\3\2\2\2CE\t\4\2\2DC\3\2\2\2EF\3\2\2\2FD\3")
        buf.write("\2\2\2FG\3\2\2\2G\16\3\2\2\2HI\7]\2\2I\20\3\2\2\2JK\7")
        buf.write("_\2\2K\22\3\2\2\2LM\7*\2\2M\24\3\2\2\2NO\7+\2\2O\26\3")
        buf.write("\2\2\2PQ\7.\2\2Q\30\3\2\2\2RS\7=\2\2S\32\3\2\2\2TU\7,")
        buf.write("\2\2U\34\3\2\2\2VW\7?\2\2W\36\3\2\2\2XZ\t\5\2\2YX\3\2")
        buf.write("\2\2Z[\3\2\2\2[Y\3\2\2\2[\\\3\2\2\2\\]\3\2\2\2]^\b\20")
        buf.write("\2\2^ \3\2\2\2_`\7\61\2\2`a\7\61\2\2ae\3\2\2\2bd\n\6\2")
        buf.write("\2cb\3\2\2\2dg\3\2\2\2ec\3\2\2\2ef\3\2\2\2fh\3\2\2\2g")
        buf.write("e\3\2\2\2hi\b\21\2\2i\"\3\2\2\2\7\2@F[e\3\b\2\2")
        return buf.getvalue()


class MatrixLangLexer(Lexer):

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    MATRIX = 1
    PRINT = 2
    PROGRAM = 3
    END = 4
    ID = 5
    INT = 6
    LBRACK = 7
    RBRACK = 8
    LPAREN = 9
    RPAREN = 10
    COMMA = 11
    SEMI = 12
    MUL = 13
    ASSIGN = 14
    WS = 15
    LINE_COMMENT = 16

    channelNames = [ u"DEFAULT_TOKEN_CHANNEL", u"HIDDEN" ]

    modeNames = [ "DEFAULT_MODE" ]

    literalNames = [ "<INVALID>",
            "'MATRIX'", "'PRINT'", "'PROGRAM'", "'END'", "'['", "']'", "'('", 
            "')'", "','", "';'", "'*'", "'='" ]

    symbolicNames = [ "<INVALID>",
            "MATRIX", "PRINT", "PROGRAM", "END", "ID", "INT", "LBRACK", 
            "RBRACK", "LPAREN", "RPAREN", "COMMA", "SEMI", "MUL", "ASSIGN", 
            "WS", "LINE_COMMENT" ]

    ruleNames = [ "MATRIX", "PRINT", "PROGRAM", "END", "ID", "INT", "LBRACK", 
                  "RBRACK", "LPAREN", "RPAREN", "COMMA", "SEMI", "MUL", 
                  "ASSIGN", "WS", "LINE_COMMENT" ]

    grammarFileName = "MatrixLang.g4"

    def __init__(self, input=None, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.9.2")
        self._interp = LexerATNSimulator(self, self.atn, self.decisionsToDFA, PredictionContextCache())
        self._actions = None
        self._predicates = None


