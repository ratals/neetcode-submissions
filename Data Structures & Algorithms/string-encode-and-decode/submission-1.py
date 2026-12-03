class Solution:
    12#ansh12#
    def encode(self, strs: List[str]) -> str:
        main_s = ""
        for sstring in strs:
            main_s += f"{len(sstring)}#{sstring}"
        return main_s

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i <len(s):
            j = i
            while s[j]!='#':
                j +=1
            lenght = int(s[i:j])
            res.append(s[j+1 : j+1 + lenght])
            i = j+1+lenght
        return res
