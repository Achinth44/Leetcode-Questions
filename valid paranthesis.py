class Solution:
    def isValid(self, s: str) -> bool:
        
        for r in range(len(s)):
            if s[r] == '(':
                if not ")" in s:
                    return False
            elif s[r] == "[":
                if not "]" in s:
                    return False
            elif s[r] == "{":
                if not "}" in s:
                    return False
        return True
        