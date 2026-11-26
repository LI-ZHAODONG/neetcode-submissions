# Set
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        set_nums = set(nums)
        sub = 0
        count = 0
        out = []
        for i in nums:
            sub = target - i
            if i == sub:
                for j in range(len(nums)):
                    if nums[j] == i:
                        out.append(j)
                        count += 1
                    if count == 2:
                        return out
            elif sub in set_nums:
                return [nums.index(i), nums.index(sub)]
