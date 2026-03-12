from tokenizer import tokenize
from utils import precedence

def apply_op(a, b, op):

    if op == '+':
        return a + b
    if op == '-':
        return a - b
    if op == '*':
        return a * b
    if op == '/':
        return a / b


def evaluate(expression):

    tokens = tokenize(expression)

    values = []
    ops = []

    i = 0

    while i < len(tokens):

        token = tokens[i]

        if token.isdigit():
            values.append(int(token))

        elif token == '(':
            ops.append(token)

        elif token == ')':

            while ops and ops[-1] != '(':

                b = values.pop()
                a = values.pop()
                op = ops.pop()

                values.append(apply_op(a, b, op))

            ops.pop()

        else:

            while (ops and precedence(ops[-1]) >= precedence(token)):

                b = values.pop()
                a = values.pop()
                op = ops.pop()

                values.append(apply_op(a, b, op))

            ops.append(token)

        i += 1

    while ops:

        b = values.pop()
        a = values.pop()
        op = ops.pop()

        values.append(apply_op(a, b, op))

    return values[0]