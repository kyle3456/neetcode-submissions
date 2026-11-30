class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        
        for i in range(len(tasks)):
            tasks[i].append(i)
        
        tasks.sort()
        prev = 0
        t = tasks[0][0]
        h = []
        heapq.heapify(h)
        res = []

        while len(res) != len(tasks):
            for i in range(prev, len(tasks)):
                if t >= tasks[i][0]:
                    heapq.heappush(h, (tasks[i][1], tasks[i][2]))
                    prev = i
                    if prev == len(tasks) - 1:
                        prev = len(tasks)
                else:
                    prev = i
                    break

            if len(h) == 0:
                t = tasks[prev][0]
                continue
            curr, index = heapq.heappop(h)
            t += curr
            res.append(index)
        
        return res
                


            

        
