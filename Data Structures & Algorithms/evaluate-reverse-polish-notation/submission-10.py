class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operations = set(["+", "-", "*", "/"])
        res = 0

        for t in tokens:
            if t in operations:
                popped1 = stack.pop()
                popped2 = stack.pop()

                if t == "+":
                    stack.append(popped1 + popped2)

                elif t == "-":
                    stack.append(popped2 - popped1)

                elif t == "*":
                    stack.append(popped1 * popped2)

                elif t == "/":
                    stack.append(int(popped2 / popped1))
                
                # print(t)
                # print(stack)
            
            else:
                stack.append(int(t))
                # print(stack)
    
        return stack[0]
            
                