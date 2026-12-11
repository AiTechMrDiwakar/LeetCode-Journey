class Solution(object):
    def topKFrequent(self, nums, k):
        # 1. Count kar lo
        count = {}
        for n in nums:
            count[n] = count.get(n, 0) + 1
        
        # 2. Bucket banao - index = frequency
        bucket = [[] for _ in range(len(nums) + 1)]
        for num, freq in count.items():
            bucket[freq].append(num)
        
        # 3. Peeche se top k utha lo
        res = []
        for i in range(len(bucket) - 1, 0, -1):
            for num in bucket[i]:
                res.append(num)
                if len(res) == k:
                    return res
        return res

