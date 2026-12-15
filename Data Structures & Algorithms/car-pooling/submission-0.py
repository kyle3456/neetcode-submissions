class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        
        pickup = defaultdict(list)
        dropoff = defaultdict(list)
        m = -1
        for curr in trips:
            num, pickup_time, dropoff_time = curr
            pickup[pickup_time].append(curr)
            dropoff[dropoff_time].append(curr)
            m = max(m, pickup_time, dropoff_time)

        
        t = 0
        cap = 0
        while t <= m:
            dropoff_needed = dropoff[t]
            for curr in dropoff_needed:
                cap -= curr[0]
            pickup_needed = pickup[t]
            for curr in pickup_needed:
                cap += curr[0]
                if cap > capacity:
                    return False

            t += 1

        return True
