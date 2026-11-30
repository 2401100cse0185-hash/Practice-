class Solution:
    def isPalindrome(self, s: str) -> bool:
        reverse=""
        for letter in s:
            if ord(letter) in range(65,91) or ord(letter) in range(97,123) or ord(letter) in range(48,58):
                reverse+=letter.lower()
        l=0 
        r=len(reverse)-1
        while(l<r):
            if reverse[l]!=reverse[r]:
                return False
            l+=1
            r-=1
        return True
        

        