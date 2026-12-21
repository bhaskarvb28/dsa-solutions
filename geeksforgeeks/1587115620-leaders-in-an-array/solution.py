class Solution:
    def leaders(self, arr: list[int]) -> list[int]:
        # code here
        n = len(arr)
        leaders = []
        j = 0
        leaders.append(arr[-1])

        for i in range(n-2, -1, -1):
            if arr[i] >= leaders[j]:
                leaders.append(arr[i])
                j += 1
        

        leaders.reverse()
        
        return leaders
        
        
            
