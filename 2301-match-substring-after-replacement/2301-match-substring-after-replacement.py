class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        m, n = len(sub), len(s)
        map_dict = defaultdict(list)
        for c1, c2 in mappings:
            map_dict[c1].append(c2)
        sub_list = []
        for c in sub:
            curr = set(map_dict[c])
            curr.add(c)
            sub_list.append(curr)
        
        def match(subs, sub_list):
            for c, c_set in zip(subs, sub_list):
                if c not in c_set:
                    return False
            return True
        
        for i in range(n-m+1):
            if match(s[i:i+m], sub_list):
                return True
        return False