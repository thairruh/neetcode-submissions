class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        longest = 0
        start = 0
        substring = set()

        for i in range(len(s)):
            while s[i] in substring:
                substring.remove(s[start])
                start += 1
            
            substring.add(s[i])

            if len(substring) > longest:
                longest = len(substring)

        return longest