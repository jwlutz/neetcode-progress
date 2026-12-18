class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        #use first word as reference, keep max(cols?) that align with rest of words
        common = strs[0]

        for s in strs[1:]:
            for i in range(len(common)):
                if i >= len(s) or s[i] != common[i]:
                    common = common[:i]
                    break
            if not common:
                return ""
        return common