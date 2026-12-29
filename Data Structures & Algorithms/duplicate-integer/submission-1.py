class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        setInts = set(nums)

        if len(setInts) == len(nums):
            # No duplicates have been removed, so no elements appear more than once.
            return True
        else:
            return False
        