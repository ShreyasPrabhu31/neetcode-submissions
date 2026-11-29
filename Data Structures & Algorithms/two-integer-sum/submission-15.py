class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # #Brute force solution: TC: O(N^2), SC: O(1)
        # for i in range(len(nums)):
        #     for j in range(i + 1, len(nums)):
        #         if nums[i] + nums[j] == target:
        #             return [i, j]
        
        #Optimized Solution: TC: O(N), SC: O(N)
        prevMap = {}

        for i, n in enumerate(nums):
            diff = target - n
            if diff in prevMap:
                return [prevMap[diff], i]
            prevMap[n] = i