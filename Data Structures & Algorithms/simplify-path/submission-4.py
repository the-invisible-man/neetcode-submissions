class Solution:
    def simplifyPath(self, path: str) -> str:
        elements = path.split('/')
        stack = []

        for token in elements:
            if token == '' or token == '.':
                continue
            if token == '..':
                if stack:
                    stack.pop()
            else:
                stack.append(token)
        
        return "/" + "/".join(stack)
