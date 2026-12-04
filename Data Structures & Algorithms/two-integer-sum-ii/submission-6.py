class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        dic = {}
        out = []
        for i in range (len(numbers)):
            diff = target - numbers[i]
            if diff in dic:
                out.append(dic[diff]+1)
                out.append(i+1)
            dic[numbers[i]] = i
        return out