class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        subStr = {}
        left = 0
        longest_substr_len = 0
        # longest_substr = ""
        for i in range(len(s)):
            if s[i] in subStr and subStr[s[i]] >= left:
                left = subStr[s[i]] + 1
            subStr[s[i]] = i
            longest_substr_len = max(longest_substr_len, i - left + 1)
            # if i - left + 1 >= longest_substr_len:
            #     longest_substr_len = i - left + 1
                # longest_substr = s[left:i+1]
        # print(longest_substr)
        return longest_substr_len