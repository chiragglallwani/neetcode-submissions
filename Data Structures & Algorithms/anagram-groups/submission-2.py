from collections import defaultdict
from typing import List
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hmap = defaultdict(list)
        for word in strs: 
            hmap[tuple(sorted(word))].append(word)
        return list(hmap.values())
            