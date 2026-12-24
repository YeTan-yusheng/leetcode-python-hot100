# 移动零

# 通过快慢指针，快指针遍历整个数组，找到不为零的位置，与slow进行交换，结束后slow遍历剩余部分置为0
# 时间复杂度 O(n)  空间复杂度 O(1)


class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        slow = 0
        for fast in range(len(nums)):
            if nums[fast] != 0:
                temp = nums[fast]
                nums[fast] = nums[slow]
                nums[slow] = temp
                slow += 1

        for slow in range(slow, len(nums)):
            nums[slow] = 0
