class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pMap = {
            ')' : '(',
            ']' : '[',
            '}' : '{'
        }

        for c in s:
            if stack and c in pMap:
                popped = stack.pop()

                if popped != pMap[c]:
                    return False
            
            else:
                stack.append(c)

        return not stack
