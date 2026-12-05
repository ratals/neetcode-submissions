class Solution:
    def isPalindrome(self, s: str) -> bool:
        final= ""
        for char in s:
            if char.isalnum():
                final += char.lower()
        
        start = 0
        end = len(final)-1

        while (start<end):
            if final[start] != final[end]:
                return False
            start +=1
            end -=1
        return True




