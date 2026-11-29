class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        longest = 0
        left = 0
        freq = {}

        for i in range(len(s)):
            freq[s[i]] = freq.get(s[i], 0) + 1 
            length = i + 1 - left
            max_freq = max(freq.values())

            replacements = length - max_freq

            while replacements > k:
                freq[s[left]] -= 1
                left += 1
                length = i + 1 - left
                max_freq = max(freq.values())
                replacements = length - max_freq

            if length > longest:
                longest = length

        return longest
            



        

        