class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = Counter(tasks)
        waitingQ = deque()
        maxHeap = [-count for count in counts.values()]

        heapq.heapify(maxHeap)
        time = 0
        while maxHeap or waitingQ:
            time += 1
            if maxHeap:
                count = 1 + heapq.heappop(maxHeap)
                if count:
                    waitingQ.append([count, time + n])
            if waitingQ:
                if waitingQ[0][1] == time:
                    heapq.heappush(maxHeap, waitingQ.popleft()[0])

        return time  
        
