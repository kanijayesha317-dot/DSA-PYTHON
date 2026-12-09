class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        allowed = [[False] * 128 for _ in range(128)]

        for old, new in mappings:
            allowed[ord(old)][ord(new)] = True

        n = len(s)
        m = len(sub)

        for i in range(n - m + 1):
            match = True

            for j in range(m):
                original = sub[j]
                target = s[i + j]

                if original != target and not allowed[ord(original)][ord(target)]:
                    match = False
                    break

            if match:
                return True

        return False