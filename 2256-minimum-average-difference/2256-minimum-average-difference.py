class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        pre = [0]

        for num in nums:
            pre.append(pre[-1] + num)
        #print(pre)

        res  = float('inf')
        min_index = 0
        for i in range(1, n + 1):
            a = (pre[i] // i)
            b = ((pre[-1] - pre[i]) // (n - i)) if i < n else 0
            ans = abs(a - b)
            #print(ans, (pre[i] // i), ((pre[-1] - pre[i]) // (n - i)), i, (n - i))
            if ans < res:
                res = ans
                min_index = i - 1
        return min_index
