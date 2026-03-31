import re

def infix_to_postfix(expression):
    # Tách token
    tokens = re.findall(r'\d+|[()+\-*/]', expression)
    
    stack = []
    output = []
    
    priority = {'+':1, '-':1, '*':2, '/':2}
    
    for token in tokens:
        if token.isdigit():
            output.append(token)
        
        elif token == '(':
            stack.append(token)
        
        elif token == ')':
            while stack and stack[-1] != '(':
                output.append(stack.pop())
            stack.pop()  # bỏ '('
        
        else:  # toán tử
            while (stack and stack[-1] != '(' and
                   priority[stack[-1]] >= priority[token]):
                output.append(stack.pop())
            stack.append(token)
    
    # pop hết stack
    while stack:
        output.append(stack.pop())
    
    return output

def eval_rpn(tokens):
    stack = []
    
    for token in tokens:
        if token in "+-*/":
            b = stack.pop()
            a = stack.pop()
            
            if token == '+':
                stack.append(a + b)
            elif token == '-':
                stack.append(a - b)
            elif token == '*':
                stack.append(a * b)
            else:
                stack.append(int(a / b))  # chia lấy phần nguyên
        else:
            stack.append(int(token))
    
    return stack[0]


expr = str(input())
print(eval_rpn(infix_to_postfix(expr)))