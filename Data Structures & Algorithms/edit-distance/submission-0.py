class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        mem = {}
        def find(ind1, ind2):
            if (ind1, ind2) in mem:
                return mem[(ind1, ind2)]
            if ind1 == len(word1):
                return len(word2) - ind2
            if ind2 == len(word2):
                return len(word1) - ind1
            if word1[ind1] == word2[ind2]:
                mem[(ind1, ind2)] = find(ind1 + 1, ind2 + 1)
                return mem[(ind1, ind2)]
            else:
                x = 1 + find(ind1 + 1, ind2)
                y = 1 + find(ind1, ind2 + 1)
                z = 1 + find(ind1 + 1, ind2 + 1)
            mem[(ind1, ind2)] = min(x, y, z)
            return min(x, y, z)
        
        return find(0, 0)
        

        