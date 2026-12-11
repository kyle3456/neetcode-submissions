class Solution:
    def predictPartyVictory(self, senate: str) -> str:

        R_total = D_total = R_kills = D_kills = 0
        for i in range(len(senate)):
            if senate[i] == "R":
                R_total += 1
            else:
                D_total += 1

        while True:
            survivors = []
            for i in range(len(senate)):
                if senate[i] == "R":
                    if D_kills != 0:
                        D_kills -= 1
                        continue
                    D_total -= 1
                    R_kills += 1
                    survivors.append(senate[i])

                    if D_total <= 0:
                        return "Radiant"
                else:
                    if R_kills != 0:
                        R_kills -= 1
                        continue
                    R_total -= 1
                    D_kills += 1
                    survivors.append(senate[i])
                    if R_total <= 0:
                        return "Dire"
            senate = "".join(survivors)
        

