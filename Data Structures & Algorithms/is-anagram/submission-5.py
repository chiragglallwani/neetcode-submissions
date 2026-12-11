class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        count = [0] * 26
        for s_item, t_item in zip(s,t):
            count[ord(s_item) - ord("a")] += 1
            count[ord(t_item) - ord("a")] -= 1
        return all(c == 0 for c in count)

        
