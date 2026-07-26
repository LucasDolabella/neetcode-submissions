from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = defaultdict(int)

        for num in nums:
            count[num] += 1
        
        sortedItems = sorted(count.items(), key=lambda x: x[1], reverse=True)

        return [num for num, freq in sortedItems[:k]]