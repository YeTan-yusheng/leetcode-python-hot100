# 无重复字符的最长子串

# 滑动窗口，通过哈希表记录每个字符最具出现过的字符位置
# 如果当前字符存在再seen中，说明出现过相同字符，为了让字串无重复，通过转跳来跳过重复字符
# 其中seen不会重置，max(l, seen[ch] + 1)是为了防止l回退到之前的位置，保证l只会向右移动
# 时间复杂度O(n) 空间复杂度O(min(n,字符集大小)) 哈希表查询和更新均为O(1)


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        seen = {}
        max_len = 0

        for r, ch in enumerate(s):
            if ch in seen:
                l = max(l, seen[ch] + 1)
            seen[ch] = r
            max_len = max(r - l + 1, max_len)

        return max_len
