class Solution:
    def simplifyPath(self, path: str) -> str:
        output = ''
        elements = []
        filtered = []
        el_tracker = -1
        slash = False

        # Clean up slashes
        for c in path:
            if c == '/' and slash:
                continue

            slash = False

            if c == '/':
                slash = True
                el_tracker += 1
                elements.append('')
                continue

            elements[el_tracker] += c

        for i in range(len(elements)):
            if elements[i] == '.':
                continue

            if elements[i] == '..':
                if i != 0 and len(filtered) > 0:
                    filtered.pop()
                continue

            if elements[i] == '':
                continue

            filtered.append(elements[i])

        return '/'+'/'.join(filtered)

