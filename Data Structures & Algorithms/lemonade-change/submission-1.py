class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        change = defaultdict(int)
        for i in range(len(bills)):
            if bills[i] == 5:
                change[5] += 1
                continue
            if bills[i] == 10:
                change[10] += 1
                change[5] -= 1
                if change[5] < 0:
                    return False
            if bills[i] == 20:
                if change[10] == 0:
                    if change[5] < 3:
                        return False
                    change[5] -= 3
                else:
                    change[20] += 1
                    change[5] -= 1
                    change[10] -= 1
                    if change[5] < 0 or change[10] < 0:
                        return False
        
        return True
