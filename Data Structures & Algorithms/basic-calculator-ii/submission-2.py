class Solution:
    def calculate(self, s: str) -> int:
        stack = []
        op = '+'
        num = 0

        for i, c in enumerate(s):
            if c.isdigit():
                num = num * 10 + int(c)
            
            if c in '-+/*' or i == len(s) - 1:
                if op == '+':
                    stack.append(num)
                elif op == '-':
                    stack.append(-num)
                elif op == '*':
                    stack.append(stack.pop() * num)
                elif op == '/':
                    stack.append(int(stack.pop() / num))

                op = c
                num = 0

        return sum(stack)
