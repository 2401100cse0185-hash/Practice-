class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        ans=0
        lastSeen={}
        left,right=0,0
        while(right<len(s)):
            if s[right] in lastSeen:
                left=max(left,lastSeen[s[right]]+1)
            lastSeen[s[right]]=right
            currentLength=right-left+1
            ans=max(ans,currentLength)
            right+=1
        return ans