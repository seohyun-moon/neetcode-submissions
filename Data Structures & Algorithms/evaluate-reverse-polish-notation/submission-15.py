class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        if len(tokens) == 1:
            return int(tokens[0])

        operands = ('+', '-', '/', '*')
        stack = []

        for i in range(len(tokens)):
            if tokens[i] in operands:
                n2 = int(stack.pop())
                n1 = int(stack.pop())
                if tokens[i] == '+':
                    n1 = n1 + n2
                elif tokens[i] == '-':
                    n1 = n1 - n2
                elif tokens[i] == '*':
                    n1 = n1 * n2
                elif tokens[i] == '/':
                    n1 = n1 / n2
                stack.append(int(n1))
            else:
                stack.append(int(tokens[i]))
        
        return stack[0]