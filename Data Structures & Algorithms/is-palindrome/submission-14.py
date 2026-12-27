class Solution:

    def is_letter_number(self,ch):
        if "a" <= ch <= "z":
            return True 
        elif "A" <= ch <= "Z":
            return True 
        elif "0" <= ch <= "9":
            return True 
        else:
            return False 

    def isPalindrome(self, s: str) -> bool:
        L = 0 
        R = len(s) - 1
        while L < R:
            if not self.is_letter_number(s[L]):
                L+=1
            elif not self.is_letter_number(s[R]):
                R-=1
            elif s[L].lower() != s[R].lower():
                return False 
            else:
                L+=1
                R-=1
        return True 


        
