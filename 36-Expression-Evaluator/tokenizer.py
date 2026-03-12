import re

def tokenize(expression):

    tokens = re.findall(r'\d+|\+|\-|\*|\/|\(|\)', expression)

    return tokens