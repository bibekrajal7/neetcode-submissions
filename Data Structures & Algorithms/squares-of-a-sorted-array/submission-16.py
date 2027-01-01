class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        neg = []
        pos = []
        res = []

        for num in nums:
            if num < 0 :
                neg.append(num)
            else:
                pos.append(num)
        
        i = len(neg) - 1
        j = 0 

        while i >= 0 and j < len(pos):
            sqr_neg = neg[i] * neg[i]
            sqr_pos = pos[j] * pos[j]
            if sqr_neg <= sqr_pos:
                res.append(sqr_neg)
                i-=1 
            else:
                res.append(sqr_pos)
                j+=1 
        
        while i>=0:
            sqr_neg = neg[i] * neg[i]
            res.append(sqr_neg)
            i-=1 
        while j< len(pos):
            sqr_pos = pos[j] * pos[j]
            res.append(sqr_pos)
            j+=1 
        
        return res 
        


        



        