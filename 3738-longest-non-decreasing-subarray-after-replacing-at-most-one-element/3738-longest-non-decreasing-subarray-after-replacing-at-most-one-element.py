
class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)

        pre = [1] * n
        suf = [1] * n

        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                pre[i] = pre[i - 1] + 1

        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                suf[i] = suf[i + 1] + 1

        res = max(pre)
        for i in range(n):
            a = pre[i - 1] if i > 0 else 0
            b = suf[i + 1] if i < n - 1 else 0

            if i > 0 and i < n - 1:
                if nums[i - 1] > nums[i + 1]:
                    res = max(res, a + 1, b + 1)
                else:
                    res = max(res, a + b + 1)
            else:
                res = max(res, a + b + 1)

        return res
