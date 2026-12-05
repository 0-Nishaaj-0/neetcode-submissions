class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        #que and heap

        count = {}
        que = deque() #(freq, time)

        for task in tasks:
            count[task] = count.get(task, 0) + 1 #{a:3}
        
        #in our heap we just want frequency
        maxHeap = []

        for value in count.values():
            maxHeap.append(-value)

        heapq.heapify(maxHeap) #initialized heap where root is most frequent
        time = 0
        while maxHeap or que:
            time+=1

            #we want to check queue if anyhting is ready
            if que and que[0][1] <= time:
                freq, coolDown = que.popleft()
                heapq.heappush(maxHeap, freq)

            if maxHeap:
                executed = heapq.heappop(maxHeap) #once we execute nect time we can exeute is after cpu cylces
                executed += 1
                if executed != 0:
                    que.append((executed, time+n+1))
        return time




