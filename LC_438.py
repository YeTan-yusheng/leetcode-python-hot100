# 找到字符串中所有字母异位词

# 定长滑动窗口，通过两个定长数组存储字母信息，当数组相等时即存在满足条件的异位词字串
# 时间复杂度O(n + m) 即O(p_len + 26s_len) 每次窗口右移都会执行一次长度为 26 的列表比较
# 空间复杂度O(1) 只使用两个定长数组，不考虑res


class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        p_len, s_len = len(p), len(s)
        if p_len > s_len:
            return []

        need = [0] * 26
        window = [0] * 26

        for i in range(p_len):
            need[ord(p[i]) - 97] += 1
            window[ord(s[i]) - 97] += 1

        res = [0] if window == need else []

        for r in range(p_len, s_len):
            window[ord(s[r]) - 97] += 1
            window[ord(s[r - p_len]) - 97] -= 1
            if window == need:
                res.append(r - p_len + 1)

        return res
