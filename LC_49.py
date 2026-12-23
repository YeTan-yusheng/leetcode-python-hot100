# 字母异位词分组


# 将字符串排序作为defaultdict字典键，将原始串添加进列表作为该键的值，存入defaultdict字典
# 最后返回字典的值列表
# 其中defaultdict继承自dict类，提供了一个默认值，当访问的键不存在时，会返回一个默认值，而不是抛出KeyError异常。

from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        records = defaultdict(list)
        for s in strs:
            sort_s = "".join(sorted(s))
            records[sort_s].append(s)
        return list(records.values())
