class Solution:
    def calculate(self, s: str) -> int:
        stack = []
        op = '+'
        num = 0

        for i in range(len(s)):
            c = s[i]
            if c.isdigit():
                num = num * 10 + int(c)
            
            if c in '+-/*' or i == len(s) - 1:
                if op == '+':
                    stack.append(num)
                elif op == '-':
                    stack.append(-num)
                elif op == '*':
                    stack.append(stack.pop() * num)
                elif op == '/':
                    stack.append(int(stack.pop() / num))

                num = 0
                op = c

        return sum(stack)
