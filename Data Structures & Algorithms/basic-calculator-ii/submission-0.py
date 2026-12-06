class Solution:
    def calculate(self, s: str) -> int:
        numbers = []
        symbols = []
        curr = 0

        for c in s:
            if c.isdigit():
                curr = curr * 10 + int(c)
            elif c in "+-*/":
                numbers.append(curr)
                symbols.append(c)
                curr = 0

        numbers.append(curr)

        res = []

        for j, op in enumerate(symbols):
            if op == '+':
                res.append(numbers[j])
            elif op == '-':
                res.append(numbers[j])
                numbers[j + 1] *= -1
            elif op == '*':
                numbers[j + 1] *= numbers[j]
            elif op == '/':
                numbers[j + 1] = int(numbers[j] / numbers[j + 1])

        res.append(numbers[-1])

        return sum(res)