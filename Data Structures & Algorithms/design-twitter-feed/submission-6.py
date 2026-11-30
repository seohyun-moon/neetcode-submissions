class Twitter:
    follow = defaultdict(int)

    def __init__(self):
        self.count = 0
        self.tweetMap = defaultdict(list) #userId -> list of [count, tweetIds]
        self.followMap = defaultdict(set) #userId -> set of followeeId

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweetMap[userId].append([self.count, tweetId])
        self.count -= 1

    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        minHeap = [] 

        self.followMap[userId].add(userId)
        for followeeId in self.followMap[userId]:             # in who the user follows
            if followeeId in self.tweetMap:
                index = len(self.tweetMap[followeeId]) - 1          # how many they follow
                count, tweetId = self.tweetMap[followeeId][index]   # get the tweet of followee
                minHeap.append([count, tweetId, followeeId, index - 1])
        heapq.heapify(minHeap)
        while minHeap and len(res) < 10:
            count, tweetId, followeeId, index = heapq.heappop(minHeap)
            res.append(tweetId)
            if index >= 0:
                count, tweetId = self.tweetMap[followeeId][index]
                heapq.heappush(minHeap, [count, tweetId, followeeId, index - 1])
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.followMap[followerId]:
            self.followMap[followerId].remove(followeeId)