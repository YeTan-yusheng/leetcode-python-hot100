# 两数之和


# 通过字典判断(目标值-当前值)是否存在
# 如果不存在，将(当前值:索引下标)键值对存入字典
# 如果存在，返回(目标值-当前值)对应的索引下标和当前索引下标


class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        records = {}
        for index, value in enumerate(nums):
            if target - value in records:
                return [records[target - value], index]
            records[value] = index
