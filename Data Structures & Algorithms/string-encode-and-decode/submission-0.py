class Solution:

    def encode(self, strs: List[str]) -> str:

        l1 = len(strs)
        for i in range(l1):
            strs[i] = f'@@@#@{(strs[i])}'
        return ''.join(strs)


    def decode(self, s: str) -> List[str]:
        s = s.split('@@@#@')[1:]
        return s

