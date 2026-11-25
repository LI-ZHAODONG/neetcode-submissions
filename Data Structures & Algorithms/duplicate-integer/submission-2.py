class Solution_BrutalForce:
    def hasDuplicate(self, nums: List[int]) -> bool:
        length = len(nums)
        for i in range(length):
           for y in range(i+1, length):
                if nums[i] == nums[y]:
                    print(nums[i], nums[y])
                    return True
        return False

class Solution_Sorting:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums.sort()
        length = len(nums)
        for i in range(length-1):
            if nums[i] == nums[i+1]:
                return True
        return False

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        for i in range(len(nums)):
            if nums[i] in seen:
                return True
            seen.add(nums[i])
        return False
