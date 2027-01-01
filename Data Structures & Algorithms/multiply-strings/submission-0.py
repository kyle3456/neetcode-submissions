class Solution:
    def multiply(self, num1: str, num2: str) -> str:

        res = 0
        multiply = 1
        ind = len(num2) - 1
        while ind != -1:
            curr = 0
            e = 1
            for i in range(len(num1) - 1, -1, -1):
                curr += int(num2[ind]) * int(num1[i]) * e
                e *= 10
        
            curr *= multiply
            multiply *= 10
            res += curr
            ind -= 1
    
        return str(res)
        
