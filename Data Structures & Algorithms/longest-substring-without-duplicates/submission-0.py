class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        L = 0 
        chr_set = set()
        max_length = 0 

        for R in range(len(s)):
            while s[R] in chr_set:
                chr_set.remove(s[L])
                L+=1 
            chr_set.add(s[R])
            length = R - L + 1 
            max_length = max(max_length, length)
        return max_length 
    

        