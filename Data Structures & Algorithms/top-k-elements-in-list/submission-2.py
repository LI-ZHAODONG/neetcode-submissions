class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic = {}
        for i in nums:
            if i in dic:
                dic[i] += 1
            else: dic[i] = 1
        dic2 = sorted(dic.items(), key=lambda x: x[1], reverse=True)
        out = []
        for j in range (k):
            out.append(dic2[j][0])
        return out