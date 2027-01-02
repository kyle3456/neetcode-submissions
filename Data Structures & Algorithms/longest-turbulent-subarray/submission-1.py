class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        needsLarger = True
        res = 1
        curr = 1
        for i in range(1, len(arr)):
            if needsLarger:
                if arr[i] > arr[i - 1]:
                    curr += 1
                else:
                    res = max(curr, res)
                    curr = 1
                needsLarger = False
            else:
                if arr[i] < arr[i - 1]:
                    curr += 1
                else:
                    res = max(curr, res)
                    curr = 1
                needsLarger = True
        res = max(curr, res)
        needsLarger = False
        res2 = 1
        curr2 = 1
        for i in range(1, len(arr)):
            if needsLarger:
                if arr[i] > arr[i - 1]:
                    curr2 += 1
                else:
                    res2 = max(curr2, res2)
                    curr2 = 1
                needsLarger = False
            else:
                if arr[i] < arr[i - 1]:
                    curr2 += 1
                else:
                    res2 = max(curr2, res2)
                    curr2 = 1
                needsLarger = True
        res2 = max(curr2, res2)
        return max(res, res2)
        
        
