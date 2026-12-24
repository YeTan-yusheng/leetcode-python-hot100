# 三数之和

# 通过排序+双指针，固定一个数，剩下两个数通过双指针遍历
# 剪枝：数组排序后，当固定的数大于0时，后续之和不可能小于0，直接打破循环
# 去重问题：当固定的数与前一个数相等时，跳过；当左指针与前一个数相等时，跳过；当右指针与后一个数相等时，跳过
# 时间复杂度 O(n^2)  空间复杂度 O(n)主要来自排序的额外开销；若按通用快排实现为O(logn)


class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        res = []
        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            if nums[i] > 0:
                break
            l = i + 1
            r = len(nums) - 1

            while l < r:
                if nums[i] + nums[l] + nums[r] > 0:
                    r -= 1
                elif nums[i] + nums[l] + nums[r] < 0:
                    l += 1
                else:
                    res.append([nums[i], nums[l], nums[r]])
                    while l < r and nums[l] == nums[l + 1]:
                        l += 1
                    while l < r and nums[r] == nums[r - 1]:
                        r -= 1
                    l += 1
                    r -= 1
        return res
