from evaluator import evaluate

print("Expression Evaluator")
print("Type 'exit' to quit\n")

while True:

    expr = input("Enter expression: ")

    if expr.lower() == "exit":
        break

    try:

        result = evaluate(expr)

        print("Result:", result)

    except Exception as e:

        print("Error:", e)