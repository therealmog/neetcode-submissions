class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numFrequencies = {}

        for each in nums:
            numFrequencies[each] = numFrequencies.get(each,0) + 1

        bestNums = [0]

        for each in numFrequencies:
            # divide and conquer approach - binary search-esque
            lb = 0
            ub = len(bestNums) -1
            mp = (lb + ub) // 2
            while lb != ub and lb < ub:
                if numFrequencies[each] > numFrequencies[bestNums[mp]]:
                    lb = mp + 1
                elif numFrequencies[each] < numFrequencies[bestNums[mp]]:
                    ub = mp - 1
                else:   # values are equal
                    lb = ub # exiting condition
            
            if len(bestNums) < k:
                bestNums.insert(mp,each)
            else:
                bestNums[mp] = each
            
        return bestNums
            
            
            