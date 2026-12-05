class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        strdic = {}

        for word in strs:
            worddic = {}

            for c in word:
                worddic[c] = worddic.get(c, 0) + 1

            key = frozenset(worddic.items())

            if key not in strdic:
                strdic[key] = []

            strdic[key].append(word)

        return list(strdic.values())


