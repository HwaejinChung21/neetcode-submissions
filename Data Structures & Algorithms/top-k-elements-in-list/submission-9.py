class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        buckets = [[] for i in range(len(nums) + 1)]
        res = []

        for n in nums:
            count[n] = 1 + count.get(n, 0)

        for key, val in count.items():
            buckets[val].append(key)

        for i in range(len(buckets) - 1, 0, -1):
            if len(buckets[i]) != 0:
                for n in buckets[i]:
                    res.append(n)

                    if len(res) == k:
                        return res
        