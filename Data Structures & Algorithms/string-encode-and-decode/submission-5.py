class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""

        for s in strs:
            res = res + str(len(s)) + "#" + s

        return res

    def decode(self, s: str) -> List[str]:
        res = []

        i = 0
        j = 0

        while i < len(s):
            if s[j] == "#":
                length = int(s[i:j])
                word = s[j + 1 : j + 1 + length]
                res.append(word)

                i = j + length + 1
                j = j + length + 1
            
            else:
                j += 1

        return res

            

