class Solution:
    def isPalindrome(self, s: str) -> bool:
    
        #pointers at each end 
        l,r = 0, len(s) - 1

        #loop through string while l < r 

        while (l<r):
            #if s[l] == s[r]
            #l+= 1 and r -= 1

            #if there not equal than break out

            if not s[l].isalnum():
                l+=1
                continue

            if not s[r].isalnum(): 
                r -=1
                continue
            #at this point we're comparing valid characters

            if s[l].lower() == s[r].lower():
                l += 1
                r -= 1
            else:
                return False
            
        
        return True