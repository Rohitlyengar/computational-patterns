class Solution:
    def dividePlayers(self, skill: List[int]) -> int:
        if sum(skill) % 2:
            return -1

        target = sum(skill) // (len(skill) // 2)
        skill.sort()

        l = 0
        r = len(skill) - 1

        res = 0
        while l < r:
            if skill[l] + skill[r] != target:
                return -1
            res += skill[l] * skill[r]
            l += 1
            r -= 1
        
        return res

