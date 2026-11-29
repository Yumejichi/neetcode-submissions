class Solution:
    def checkValidString(self, s: str) -> bool:
        memo = {}
        def dfs(index, left, right):
            if (index, left,right) in memo:
                return memo[(index, left, right)]
            if index == len(s) and left == right:
                return True
            elif index == len(s):
                return False
            if left < right:
                return False
            
            if s[index] == "(":
                if dfs(index+1, left+1, right):
                    memo[(index, left, right)] = True
                    return memo[(index, left, right)]
            elif s[index] == ")":
                if dfs(index+1, left, right+1):
                    memo[(index, left, right)] = True
                    return memo[(index, left, right)]
            else:
                # use as left
                res = dfs(index+1, left+1, right) or dfs(index+1, left, right+1) or dfs(index+1, left, right)
                memo[(index, left, right)] = res
                if res:
                    return memo[(index, left, right)]
            memo[(index, left, right)] = False
            return memo[(index, left, right)]
        return dfs(0,0,0)