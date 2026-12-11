class Twitter:

    def __init__(self):
        self.following = defaultdict(set) # userId -> following Ids
        self.tweets = defaultdict(list) # userId -> time, TweetId
        self.timeStamp = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((self.timeStamp, tweetId))
        self.timeStamp -= 1

    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        maxHeap = []

        users = self.following[userId]
        users.add(userId)

        for user in users:
            if self.tweets[user]:
                idx = len(self.tweets[user]) - 1
                timeStamp, tweetId = self.tweets[user][idx]
                maxHeap.append((timeStamp, tweetId, user, idx - 1))
        heapq.heapify(maxHeap)

        while maxHeap and len(res) < 10:
            timeStamp, tweetId, user, idx = heapq.heappop(maxHeap)
            res.append(tweetId)

            if idx >= 0:
                timeStamp, tweetId = self.tweets[user][idx]
                heapq.heappush(maxHeap, (timeStamp, tweetId, user, idx - 1))
        
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)
