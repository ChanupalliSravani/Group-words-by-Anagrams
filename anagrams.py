class Solution:
    def groupAnagrams(self, strs):
        groups = {}

        for i in strs:
            temp = ''.join(sorted(i))

            if temp in groups:
                groups[temp].append(i)
            else:
                groups[temp] = [i]

        return list(groups.values())
