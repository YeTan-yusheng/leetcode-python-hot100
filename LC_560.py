# 和为 K 的子数组

# 前缀和 + 哈希表
# 将前缀和存入哈希表，key为前缀和，value为出现次数，每次检查当前前缀和-k是否存在
# 如果存在，则说明从前缀和-k到当前前缀和的子数组和为k，累加出现次数
# 注意：前缀和为0的情况需要初始化为1，因为如果下标为0的子数组本身和就等于k，要找到prefixSum-k就是0，如果不初始化会漏掉这个情况
# 每次更新结果时，需要累加计数，因为一个前缀和可能会在不同位置重复出现多次，每一次出现都对应一个合法的左边界。
# 时间复杂度O(n) 空间复杂度O(n) 用于存储前缀和的哈希表


from typing import List


class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefixCount = {0: 1}
        prefixSum = 0
        res = 0

        for num in nums:
            prefixSum += num

            if prefixSum - k in prefixCount:
                res += prefixCount[prefixSum - k]

            prefixCount[prefixSum] = prefixCount.get(prefixSum, 0) + 1
        return res
