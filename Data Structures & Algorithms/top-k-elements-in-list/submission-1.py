class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        occur = {}
        ans = []

        for num in nums:
            occur[num] = occur.get(num, 0) + 1
        
        for i in range(k):
            maxVal = max(occur, key=occur.get)
            ans.append(maxVal)
            occur.pop(maxVal)
        
        return ans






            
        

        

