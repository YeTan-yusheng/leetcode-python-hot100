# 最长连续序列


# 数组去重后，从前一个元素不在set里的当前元素作为起点，向右循环查找length长度是否存在在set里，直到不存在为止，更新最大长度
# 虽然是for嵌套while，但每个元素最多只会被遍历两次，一次是判断是否可能是起点，一次是判断是否在连续的区间里。时间复杂度𝑂(𝑛)


class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        set_nums = set(nums)
        res = 0
        for num in set_nums:
            if num - 1 in set_nums:
                continue
            length = 1
            while num + length in set_nums:
                length += 1

            res = max(res, length)
        return res
