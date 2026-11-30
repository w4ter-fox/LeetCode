from collections import defaultdict

class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        first_seen_s = defaultdict(lambda: -1)
        first_seen_t = defaultdict(lambda: -1)

        for i, (char_s, char_t) in enumerate(zip(s, t)):
            if first_seen_s[char_s] != first_seen_t[char_t]:
                return False
            
            if first_seen_s[char_s] == -1:
                first_seen_s[char_s] = i
                first_seen_t[char_t] = i

        return True
