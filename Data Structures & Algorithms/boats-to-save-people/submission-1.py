class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()
        right = len(people) - 1
        left = 0
        res = 0
        while left < right:

            curr = people[left] + people[right]
            if curr <= limit:
                res += 1
                right -= 1
                left += 1
                if left - 1 == right:
                    res -= 1
            else:
                right -= 1
                res += 1
        

            
        return res + 1
        
        