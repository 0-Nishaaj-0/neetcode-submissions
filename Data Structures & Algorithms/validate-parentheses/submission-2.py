class Solution:
    def isValid(self, s: str) -> bool:
        map = {')':'(', ']':'[', '}':'{'}
        #push opening brackets onto task. pop it if i see the opening in the stack
        stack = []
        for brak in s:
            #push an opening braket

            if brak in map.values():
                stack.append(brak)
            
            else:
                if stack and map[brak]==stack[-1]:
                    stack.pop()
                else:
                    return False
        
        if not stack:
            return True
        return False


        