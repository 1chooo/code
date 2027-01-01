"""
Author: 1chooo<hugo970217@gmail.com>
Problem: https://leetcode.com/problems/design-twitter/
Pattern: Design + Heap (K-way Merge of Per-user Tweet Lists)
Time: postTweet/follow/unfollow O(1), getNewsFeed O(F + 10 log F), Space: O(U + T)
"""

import heapq
from collections import defaultdict
from typing import List


class Twitter:

    def __init__(self):
        self.time = 0                          # global timestamp, increases per tweet
        self.tweets = defaultdict(list)        # userId -> [(time, tweetId)], oldest first
        self.following = defaultdict(set)      # followerId -> {followeeId}

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((self.time, tweetId))
        self.time += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        users = self.following[userId] | {userId}

        # Seed a max-heap (negated time) with each user's newest tweet
        heap = []
        for u in users:
            user_tweets = self.tweets.get(u)
            if user_tweets:
                idx = len(user_tweets) - 1
                time, tweet_id = user_tweets[idx]
                heap.append((-time, tweet_id, u, idx))
        heapq.heapify(heap)

        # K-way merge: pop the newest, then push that user's next-older tweet
        feed = []
        while heap and len(feed) < 10:
            _, tweet_id, u, idx = heapq.heappop(heap)
            feed.append(tweet_id)
            if idx > 0:
                time, next_id = self.tweets[u][idx - 1]
                heapq.heappush(heap, (-time, next_id, u, idx - 1))
        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)
