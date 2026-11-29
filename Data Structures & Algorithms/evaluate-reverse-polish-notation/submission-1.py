class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        stack = []

        for i in range(len(tokens)):
            
            if tokens[i] == '+':
                a = stack.pop()
                b = stack.pop()
                stack.append(b + a)
                continue

            if tokens[i] == '-':
                a = stack.pop()
                b = stack.pop()
                stack.append(b - a)
                continue

            if tokens[i] == '*':
                a = stack.pop()
                b = stack.pop()
                stack.append(b * a)
                continue

            if tokens[i] == '/':
                a = stack.pop()
                b = stack.pop()
                stack.append(int(b / a))
                continue

            stack.append(int(tokens[i]))

        return stack[0]