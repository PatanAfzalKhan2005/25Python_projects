def precedence(op):

    if op in ('+', '-'):
        return 1
    if op in ('*', '/'):
        return 2
    return 0