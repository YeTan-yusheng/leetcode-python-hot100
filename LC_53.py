# 最大子数组和
# 贪心算法，每次遍历到一个数，就将它加入到count中
# 如果count为负数，则将count置为0从下一个数开始重新计算，因为负数会拉低后面正数的和
# 时间复杂度O(n) 空间复杂度O(1)


class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        count = 0
        res = float("-inf")

        for i in range(len(nums)):
            count += nums[i]
            res = max(res, count)
            if count < 0:
                count = 0

        return res


# 动态规划，dp记录以nums[i]结尾的最大子数组和
# 如果dp + nums[i] > nums[i]，则说明nums[i]可以加入到前面的子数组中，否则就从nums[i]重新开始计算
# 结果取每次dp，res中的最大值
# 时间复杂度O(n) 空间复杂度O(1)/O(n)


class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        res = nums[0]
        dp = nums[0]

        for i in range(1, len(nums)):
            dp = max(dp + nums[i], nums[i])
            res = max(dp, res)

        return res
