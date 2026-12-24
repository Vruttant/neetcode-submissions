from collections import defaultdict
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        cache = defaultdict(int)

        for num in nums:
            cache[num] += 1 

            if cache[num] > 1:
                return True 
        
        return False