class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 != 0:
            return False
        
        pair = {')': '(', '}': '{', ']': '['}

        stack = []

        for p in s:
            if p in pair:
                if not stack or stack.pop() != pair[p]:
                    return False
            else:
                stack.append(p)
        
        return not stack