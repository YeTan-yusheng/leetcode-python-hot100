# 盛水最多的容器

# 通过双指针，从左右向中间遍历，取较短高度*距离，更新最大面积
# 时间复杂度 O(n)  空间复杂度 O(1)


class Solution:
    def maxArea(self, height: list[int]) -> int:
        l = 0
        r = len(height) - 1
        area = 0
        while l < r:
            area = max(area, (r - l) * min(height[r], height[l]))
            if height[l] < height[r]:
                l += 1
            elif height[l] > height[r]:
                r -= 1
            else:
                l += 1
                r -= 1

        return area
