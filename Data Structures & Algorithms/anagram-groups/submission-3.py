from collections import defaultdict
from typing import List


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)

        for word in strs:
            label = "".join(sorted(word))  # "tea" -> "aet"
            groups[label].append(word)

        return list(groups.values())