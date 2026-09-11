Operators = set(['+', '-', '*', '/', '(', ')', '^'])

Priority = {
    '+': 1,
    '-': 1,
    '*': 2,
    '/': 2,
    '^': 3
}


def infixToPostfix(expression):
    stack = []
    output = ''

    for character in expression:

        # If operand, add to output
        if character not in Operators:
            output += character

        # If opening bracket
        elif character == '(':
            stack.append(character)

        # If closing bracket
        elif character == ')':
            while stack and stack[-1] != '(':
                output += stack.pop()

            stack.pop()

        # If operator
        else:
            while (stack and stack[-1] != '(' and
                   Priority[character] <= Priority[stack[-1]]):
                output += stack.pop()

            stack.append(character)

    # Pop remaining operators
    while stack:
        output += stack.pop()

    return output


expression = input("Enter infix expression: ")

print("Infix notation:", expression)
print("Postfix notation:", infixToPostfix(expression))
