class Solution:
    def minAddToMakeValid(self, s: str) -> int:
        
        if len(s) == 1:
            return 1

        parens = {"(": ")"}

        running_count = 0

        stack = collections.deque()

        for c in s:

            if stack and c == parens.get(stack[-1]):
                stack.pop()
                running_count -= 1
            else:
                stack.append(c)
                running_count += 1

        return len(stack)

