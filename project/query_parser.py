from antlr4 import (
    CommonTokenStream,
    InputStream,
    ParserRuleContext,
    ParseTreeListener,
    ParseTreeWalker,
)
from antlr4.error.ErrorListener import ErrorListener

from .build.query_grammarLexer import query_grammarLexer
from .build.query_grammarParser import query_grammarParser


def program_to_tree(program: str) -> tuple[ParserRuleContext, bool]:
    has_errors = False

    def mark_error(*_):
        nonlocal has_errors
        has_errors = True

    errors = ErrorListener()
    errors.syntaxError = mark_error

    lexer = query_grammarLexer(InputStream(program))
    parser = query_grammarParser(CommonTokenStream(lexer))
    for recognizer in (lexer, parser):
        recognizer.removeErrorListeners()
        recognizer.addErrorListener(errors)

    tree = parser.prog()
    return tree, not has_errors


def nodes_count(tree: ParserRuleContext) -> int:
    count = 0

    def count_node(_):
        nonlocal count
        count += 1

    listener = ParseTreeListener()
    listener.enterEveryRule = count_node
    listener.visitTerminal = count_node
    listener.visitErrorNode = count_node
    ParseTreeWalker.DEFAULT.walk(listener, tree)
    return count


def tree_to_program(tree: ParserRuleContext) -> str:
    tokens = tree.parser.getTokenStream()
    offset = 0 if tree.parentCtx is None else tree.start.tokenIndex
    parts = []

    def write_terminal(node):
        nonlocal offset
        index = node.getSymbol().tokenIndex
        parts.append(tokens.getText(offset, index))
        offset = index + 1

    listener = ParseTreeListener()
    listener.visitTerminal = write_terminal
    ParseTreeWalker.DEFAULT.walk(listener, tree)
    return "".join(parts)
