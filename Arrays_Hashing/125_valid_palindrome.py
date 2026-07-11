class Solution:
    def isPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s) - 1


        while left < right:


            # Skip characters that are not letters or digits
            while left < right and not s[left].isalnum():
                left += 1
               


            while left < right and not s[right].isalnum():
                right -= 1


            # Compare characters (ignore case)
            if s[left].lower() != s[right].lower():
                return False


            left += 1
            right -= 1


        return True
    
#2 another way to solve
class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned = ""


        for ch in s:
            if ch.isalnum():
                cleaned += ch.lower()


        return cleaned == cleaned[::-1]


    