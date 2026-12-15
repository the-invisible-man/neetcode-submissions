class Solution:
    def calculate(self, s: str) -> int:
        number = 0
        stack = []
        op = '+'

        for i, c in enumerate(s):    
            if c.isdigit():
                number = number * 10 + int(c)

            if c in '+-*/' or i == len(s) - 1:
                if op == '+':
                    stack.append(number)
                elif op == '-':
                    stack.append(-number)
                elif op == '*':
                    stack.append(stack.pop() * number)
                elif op == '/':
                    stack.append(int(stack.pop() / number))

                op = c
                number = 0

        return sum(stack)