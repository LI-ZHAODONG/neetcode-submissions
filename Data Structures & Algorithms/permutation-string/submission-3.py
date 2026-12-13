class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        count1 = {}
        count2 = {}

        if len(s1) > len(s2):
            return False
        
        for i in s1:
            count1[i] = count1.get(i, 0) + 1
         
        for j in range(len(s1)):
            count2[s2[j]] = count2.get(s2[j], 0) + 1

        if count1 == count2:
            return True
        
        l = 0
        for r in range(len(s1), len(s2)):
            count2[s2[r]] = count2.get(s2[r], 0) + 1
            count2[s2[l]] -= 1
            if count2[s2[l]] == 0:
                del count2[s2[l]]
            l += 1
            if count1 == count2:
                return True
        return False