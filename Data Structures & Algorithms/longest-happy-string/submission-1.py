class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        CurrA = 0
        CurrB = 0
        CurrC = 0
        res = []
        while a > 0 or b >0 or c > 0:
            if a >= b and a >= c:
                if CurrA != 2:
                    CurrA += 1
                    CurrB = 0
                    CurrC = 0
                    a -= 1
                    res.append("a")
                else:
                    if b == 0 and c == 0:
                        return "".join(res)
                    if b > c:
                        CurrB += 1
                        CurrA = 0
                        b -= 1
                        res.append("b")
                    else:
                        CurrC += 1
                        CurrA = 0
                        c -= 1
                        res.append("c")

            elif b >= a and b >= c:
                if CurrB != 2:
                    CurrB += 1
                    CurrA = 0
                    CurrC = 0
                    b -= 1
                    res.append("b")
                else:
                    if a == 0 and c == 0:
                        return "".join(res)
                    if a > c:
                        CurrA += 1
                        CurrB = 0
                        a -= 1
                        res.append("a")
                    else:
                        CurrC += 1
                        CurrB = 0
                        c -= 1
                        res.append("c")
            else:
                if CurrC != 2:
                    CurrC += 1
                    CurrB = 0
                    CurrA = 0
                    c -= 1
                    res.append("c")
                else:
                    if a ==0 and b == 0:
                        return "".join(res)
                    if a > b:
                        CurrA += 1
                        CurrC = 0
                        a -= 1
                        res.append("a")
                    else:
                        CurrB += 1
                        CurrC = 0
                        b -= 1
                        res.append("b")
        
        return "".join(res)