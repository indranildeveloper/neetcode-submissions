class Solution:
    def simplifyPath(self, path: str) -> str:
        # Time Complexity -> O(n)
        # Space Complexity -> O(n)
        stack = []
        current = ""

        for ch in path + "/":
            if ch == "/":
                if current == "..":
                    if stack:
                        stack.pop()
                elif current != "" and current != ".":
                    stack.append(current)
                current = ""
            else:
                current += ch
        
        return "/" + "/".join(stack)