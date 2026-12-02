class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        len_s = len(s)
        len_t = len(t)

        if(len_s != len_t):
            return False


        else:
            hash_s = dict()
            hash_t = dict()

            for i in range(len_s):
                if s[i] in hash_s:
                    hash_s[s[i]] += 1
                else:
                    hash_s[s[i]] = 1

                if t[i] in hash_t:
                    hash_t[t[i]] += 1
                else:
                    hash_t[t[i]] = 1


        for i in hash_s.keys():
            if (hash_s.get(i) != hash_t.get(i)):
                return False
        return True




            





        