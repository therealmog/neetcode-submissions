class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # Item followed by number of times
        counts = {}

        duplicate = False
        for each in nums:
            if each in counts:
                duplicate = True
                break
            else:
                counts[each] = 1
        
        if not duplicate:
            return False
        else:
            return True
            
        
        