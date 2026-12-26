class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        substr = {}
        left = 0
        longest_repeating_len = 0
        maxCharCountWindow = 0
        for i in range(len(s)):
            substr[s[i]]= 1 + substr.get(s[i], 0)
            maxCharCountWindow = max(maxCharCountWindow, substr[s[i]])
            while (i - left + 1) - maxCharCountWindow > k:
                substr[s[left]] -= 1
                left += 1      
            longest_repeating_len = max(longest_repeating_len, i - left + 1)
        return longest_repeating_len      
