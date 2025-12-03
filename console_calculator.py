#!/usr/bin/env python3
"""
Console Calculator (supports + - * /)

Usage:
  python3 console-calculator.py

Type an arithmetic expression using numbers and + - * / and parentheses, e.g.: 
  2+2
  (3 + 4) * 5 / 2

Commands inside the REPL:
  exit, quit, q    - exit the program
  help             - show this help

Safe evaluation: this script uses Python's ast module to parse and evaluate expressions
and only allows numeric literals, binary operations with + - * /, unary +/-, and parentheses.

Git / GitHub quick steps (assuming you have git configured):

1) Create a local repository (run from the folder that will contain this file):
   git init
   git add console-calculator.py
   git commit -m "Add console console-calculator"
   git branch -M main

2a) If you already created a GitHub repo named "console-calculator" under your account
    and want to push via HTTPS:
   git remote add origin https://github.com/Rodion-S0609/console-calculator.git
   git push -u origin main

2b) If you prefer using the GitHub CLI (recommended) and want to create+push in one step:
   gh repo create Rodion-S0609/console-calculator --public --source=. --remote=origin --push

Notes:
- If pushing over HTTPS, Git may ask for username/password or a personal access token.
- If using SSH, make sure your SSH key is added to your GitHub account and use the SSH URL:
   git remote add origin git@github.com:Rodion-S0609/console-calculator.git

"""

import ast
import operator
import sys

# Allowed binary operators mapping
BIN_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
}

# Allowed unary operators
UNARY_OPS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def safe_eval(node):
    """Recursively evaluate an AST node allowing only numbers and + - * / operations."""
    if isinstance(node, ast.Expression):
        return safe_eval(node.body)

    if isinstance(node, ast.BinOp):
        if type(node.op) not in BIN_OPS:
            raise ValueError(f"Operator {type(node.op).__name__} is not allowed")
        left = safe_eval(node.left)
        right = safe_eval(node.right)
        try:
            return BIN_OPS[type(node.op)](left, right)
        except ZeroDivisionError:
            raise ZeroDivisionError("Division by zero")

    if isinstance(node, ast.UnaryOp):
        if type(node.op) not in UNARY_OPS:
            raise ValueError(f"Unary operator {type(node.op).__name__} is not allowed")
        operand = safe_eval(node.operand)
        return UNARY_OPS[type(node.op)](operand)

    if isinstance(node, ast.Num):  # Python <3.8
        return node.n

    if isinstance(node, ast.Constant):  # Python 3.8+
        if isinstance(node.value, (int, float)):
            return node.value
        raise ValueError("Only numeric constants are allowed")

    # Parentheses are represented in the AST structure (they influence precedence),
    # so no separate handling required.

    raise ValueError(f"Unsupported expression: {ast.dump(node)}")


def evaluate_expression(expr: str):
    expr = expr.strip()
    if not expr:
        raise ValueError("Empty expression")
    try:
        parsed = ast.parse(expr, mode="eval")
    except SyntaxError as e:
        raise ValueError("Syntax error in expression") from e
    return safe_eval(parsed)


def repl():
    print("Console Calculator — supports + - * / (type 'help' for commands)")
    while True:
        try:
            s = input('> ')
        except (EOFError, KeyboardInterrupt):
            print('\nGoodbye!')
            return

        if not s:
            continue
        cmd = s.strip().lower()
        if cmd in ('exit', 'quit', 'q'):
            print('Bye!')
            return
        if cmd == 'help':
            print("Type an arithmetic expression using numbers and + - * / and parentheses.\nType 'exit' to quit.")
            continue

        try:
            result = evaluate_expression(s)
        except Exception as e:
            print(f"Error: {e}")
        else:
            # Print integer without decimal point when possible
            if isinstance(result, float) and result.is_integer():
                print(int(result))
            else:
                print(result)


if __name__ == '__main__':
    repl()
