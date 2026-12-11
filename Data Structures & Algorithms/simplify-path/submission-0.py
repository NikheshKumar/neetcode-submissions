class Solution:
    def simplifyPath(self, path: str) -> str:

        stack = []
        path = path.split("/")
        curr = ""

        for p in path:
            if p=="." or p=="":
                continue

            elif p=="..":
                if stack:
                    stack.pop()

            else:
                stack.append(p)

        print(path)

        return "/"+ "/".join(stack)
        