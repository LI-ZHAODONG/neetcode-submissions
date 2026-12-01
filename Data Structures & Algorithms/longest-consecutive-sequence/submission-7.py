class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = sorted(nums)
        maximum = []
        count = 1
        if not nums:
            return 0
            
        for i in range (len(nums) - 1):
            if nums[i] == nums[i + 1]:
                continue
            if nums[i] + 1 == nums[i + 1]:
                count += 1
            if nums[i] != nums[i + 1] and nums[i] + 1 != nums[i + 1]:
                maximum.append(count)
                count = 1
        maximum.append(count)
            
        return max(maximum)