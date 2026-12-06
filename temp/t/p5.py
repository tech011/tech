# 5 – Infix to Postfix, Prefix Conversion and Expression Evaluation
# 1. Aim - Implement a Python program using stacks to convert infix expressions into postfix 
# and prefix notations and evaluate the resulting expressions.



# Infix to Postfix and Infix to Prefix Conversion Using Stack

def precedence(op):
     if op in ('+', '-'):
           return 1
     elif op in ('*', '/', '%'):
           return 2
     elif op == '^':
           return 3
     return 0


def tokenize(expression):
     tokens = []
     i = 0

     while i < len(expression):
           ch = expression[i]

           if ch.isspace():
                i += 1

           elif ch.isalnum() or ch == '.':
                token = ch
                i += 1

                while i < len(expression) and (
                     expression[i].isalnum() or expression[i] == '.'
                ):
                     token += expression[i]
                     i += 1

                tokens.append(token)

           elif ch in '+-*/%^()':
                tokens.append(ch)
                i += 1

           else:
                raise ValueError(f"Invalid character: {ch}")

     return tokens


# Infix to Postfix Conversion
def infix_to_postfix(expression):
   tokens = tokenize(expression)
   stack = []
   postfix = []

   for token in tokens:

    if token not in ('+', '-', '*', '/', '%', '^', '(', ')'):
        postfix.append(token)

    elif token == '(':
        stack.append(token)

    elif token == ')':
        while stack and stack[-1] != '(':
             postfix.append(stack.pop())

        if not stack:
             raise ValueError("Mismatched parentheses")

        stack.pop()

    else:
        while stack and stack[-1] != '(' and (
             precedence(stack[-1]) > precedence(token)
             or (
                 precedence(stack[-1]) == precedence(token)
                 and token != '^'
             )
        ):
             postfix.append(stack.pop())

        stack.append(token)

   while stack:
       if stack[-1] == '(':
           raise ValueError("Mismatched parentheses")
       postfix.append(stack.pop())

   return postfix


# Infix to Prefix Conversion
def infix_to_prefix(expression):
   tokens = tokenize(expression)

   if not tokens:
       raise ValueError("Expression cannot be empty")

   operators = ('+', '-', '*', '/', '%', '^')
   position = 0

   # Parse an operand or parenthesized expression
   def parse_primary():
       nonlocal position

       if position >= len(tokens):
           raise ValueError("Incomplete expression")

       token = tokens[position]

       if token == '(':
           position += 1
           node = parse_expression(0)

           if position >= len(tokens) or tokens[position] != ')':
               raise ValueError("Mismatched parentheses")

           position += 1
           return node

       if token in operators or token == ')':
           raise ValueError("Expected an operand")

       position += 1
       return token


   # Build expression according to precedence
   def parse_expression(min_precedence):
       nonlocal position

       left = parse_primary()

       while position < len(tokens):
           op = tokens[position]

           if op not in operators:
               break

           p = precedence(op)

           if p < min_precedence:
               break

           position += 1

           if op == '^':
               right = parse_expression(p)
           else:
               right = parse_expression(p + 1)

           left = (op, left, right)

       return left


   tree = parse_expression(0)

   if position != len(tokens):
       raise ValueError(f"Unexpected token: {tokens[position]}")

   # Preorder traversal produces prefix notation
   def preorder(node):
       if isinstance(node, tuple):
           return (
               [node[0]]
               + preorder(node[1])
               + preorder(node[2])
           )
       return [node]

   return preorder(tree)


# Main Menu
def main():
    while True:
        print("\n--- INFIX EXPRESSION CONVERSION ---")
        print("1. Infix to Postfix")
        print("2. Infix to Prefix")
        print("3. Exit")

        choice = input("Enter your choice: ")

        try:
              if choice == '1':
                  expression = input("Enter infix expression: ")
                  postfix = infix_to_postfix(expression)
                  print("Postfix:", " ".join(postfix))

              elif choice == '2':
                  expression = input("Enter infix expression: ")
                  prefix = infix_to_prefix(expression)
                  print("Prefix:", " ".join(prefix))

              elif choice == '3':
                  print("Program terminated.")
                  break

              else:
                  print("Invalid choice. Please try again.")

        except ValueError as error:
              print("Error:", error)


if __name__ == "__main__":
     main()








Algorithm 1: Infix to Postfix Conversion
Purpose: Convert an infix expression into postfix notation using a stack to manage operators and parentheses.

Algorithm: InfixToPostfix(infix)
1. Start.
2. Initialize an empty stack S and an empty postfix expression.
3. Scan the infix expression from left to right, one token at a time.
4. If the token is an operand, append it to the postfix expression.
5. If the token is an opening parenthesis (, push it onto the stack.
6. If the token is a closing parenthesis ), pop and append operators until ( is found. Remove ( from the stack.
7. If the token is an operator:
   - While the stack is not empty, the top is not (, and the top operator has higher precedence (or equal precedence for left-associative operators), pop and append the top operator.
   - Push the current operator onto the stack.
8. Repeat Steps 3–7 until the entire expression is scanned.
9. Pop and append all remaining operators from the stack.
10. Display the postfix expression.
11. Stop.


Algorithm 2: Postfix Evaluation
Purpose: Evaluate a postfix expression using a stack.

Algorithm: EvaluatePostfix(postfix)
1. Start.
2. Initialize an empty stack S.
3. Scan the postfix expression from left to right, one token at a time.
4. If the token is an operand, convert it into a number and push it onto the stack.
5. If the token is an operator:
   - Pop the top element and store it as operand2.
   - Pop the next element and store it as operand1.
   - Apply the operator as operand1 operator operand2.
   - Push the result onto the stack.
6. Repeat Steps 3–5 until all tokens are processed.
7. The final element in the stack is the result.
8. Display the result.
9. Stop.


Algorithm 3: Infix to Prefix Conversion
Purpose: Convert an infix expression into prefix notation using a stack.

Algorithm: InfixToPrefix(infix)
1. Start.
2. Reverse the infix expression.
3. Replace every opening parenthesis ( with a closing parenthesis ) and every closing parenthesis ) with an opening parenthesis (.
4. Initialize an empty operator stack S and an empty postfix expression.
5. Scan the reversed expression from left to right.
6. If the token is an operand, append it to the output expression.
7. If the token is an opening parenthesis (, push it onto the stack.
8. If the token is a closing parenthesis ), pop and append operators until an opening parenthesis ( is found. Remove the opening parenthesis from the stack.
9. If the token is an operator:
   - Pop operators from the stack according to precedence and associativity, and append them to the output expression.
   - Push the current operator onto the stack.
10. Repeat Steps 5–9 until all tokens are processed.
11. Pop and append all remaining operators from the stack.
12. Reverse the resulting postfix expression to obtain the prefix expression.
13. Display the prefix expression.
14. Stop.


Algorithm 4: Prefix Evaluation
Purpose: Evaluate a prefix expression using a stack.

Algorithm: EvaluatePrefix(prefix)
1. Start.
2. Initialize an empty stack S.
3. Scan the prefix expression from right to left.
4. If the token is an operand, push it onto the stack.
5. If the token is an operator:
   - Pop the top element and store it as operand1.
   - Pop the next element and store it as operand2.
   - Perform the operation operand1 operator operand2.
   - Push the result onto the stack.
6. Repeat Steps 3–5 until all tokens are processed.
7. The remaining element in the stack is the final result.
8. Display the result.
9. Stop.