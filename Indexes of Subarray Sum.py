class Solution:
    def subarraySum(self, arr, target):
        a = 0
        s = 0
        for i in range(len(arr)):
            a += arr[i]
            while a > target and s < i:
                a -= arr[s]
                s += 1
            if a == target:
                return [s + 1, i + 1]  
        return [-1]
        