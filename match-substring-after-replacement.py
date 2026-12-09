class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        masks = [0] * 128

        for char in sub:
            masks[ord(char)] |= 1 << ord(char)

        for old, new in mappings:
            masks[ord(old)] |= 1 << ord(new)

        width = len(sub)
        for start in range(len(s) - width + 1):
            for offset, char in enumerate(sub):
                if not (masks[ord(char)] & (1 << ord(s[start + offset]))):
                    break
            else:
                return True

        return False
