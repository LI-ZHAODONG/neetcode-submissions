class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic = {}
        freq = [[] for i in range(len(nums) + 1)]

        for i in nums:
            dic[i] = 1 + dic.get(i, 0)
        for j, o in dic.items():
            freq[o].append(j)
        
        res = []
        for n in range(len(freq) - 1, 0, -1):
            for m in freq[n]:
                res.append(m)
                if len(res) == k:
                    return res