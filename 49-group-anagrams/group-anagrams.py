class Solution(object):
    def groupAnagrams(self, strs):
        key=""
        grp={}
        for x in strs:
            key=''.join(sorted(x))
            if key in grp:
                grp[key].append(x)
            else:
                grp[key]=[x] 
        return [grp[x] for x in grp]       