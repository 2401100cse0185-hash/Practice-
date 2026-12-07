class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        total=0
        curr=0
        start=0
        for i in range(len(gas)):
            diff=gas[i]-cost[i]
            total+=diff
            curr+=diff
            if curr<0:
                start=i+1
                curr=0
        if total<0:
            return -1
        return start



        