class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        string = []

        for ch in s:
            if ch.isalnum(): # checks if a char is alphanumeric
                string.append(ch.lower())

        start, end = 0, len(string) - 1

        while start < end:

            if string[start] != string[end]:
                return False

            start += 1
            end -= 1

        return True