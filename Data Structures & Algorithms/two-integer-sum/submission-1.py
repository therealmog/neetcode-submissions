class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(len(nums)):
            toLookFor = target-nums[i]
            if toLookFor in nums:
                temp = nums
                temp.pop(i)
                if toLookFor in temp:
                    toReturn = [i,temp.index(toLookFor)]
                    toReturn.sort()
                    return toReturn
        
