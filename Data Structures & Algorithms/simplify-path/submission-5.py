class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []
        elements = path.split('/')

        for el in elements:
            if el == '' or el == '.':
                continue

            if el == '..':
                if len(stack):
                    stack.pop()
                continue

            stack.append(el)

        return '/' + '/'.join(stack)
