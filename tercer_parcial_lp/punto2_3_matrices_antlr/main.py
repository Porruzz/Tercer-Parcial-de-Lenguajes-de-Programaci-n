import sys
from antlr4 import FileStream, CommonTokenStream

from MatrixLangLexer import MatrixLangLexer
from MatrixLangParser import MatrixLangParser
from MatrixEvaluator import MatrixEvaluator


def run_file(path: str) -> None:
    input_stream = FileStream(path, encoding="utf-8")
    lexer = MatrixLangLexer(input_stream)
    tokens = CommonTokenStream(lexer)
    parser = MatrixLangParser(tokens)

    tree = parser.program()
    evaluator = MatrixEvaluator()
    evaluator.visit(tree)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Uso: python3 main.py archivo.mtx")
        sys.exit(1)

    run_file(sys.argv[1])
