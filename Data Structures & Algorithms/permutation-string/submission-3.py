from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        if n1 > n2:
            return False
        
        count1 = Counter(s1)
        windowCount = Counter(s2[:n1])

        if count1 == windowCount:  #permutation already found
            return True
        
        for i in range(n1, n2):
            windowCount[s2[i]] += 1
            olChar = s2[i-n1]
            windowCount[olChar] -= 1

            if count1 == windowCount:
                return True
        return False