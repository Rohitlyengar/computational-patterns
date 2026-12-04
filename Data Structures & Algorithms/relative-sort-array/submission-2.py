class Solution:
    def relativeSortArray(self, arr1: List[int], arr2: List[int]) -> List[int]:
        index = Counter(arr1)
        res = []

        for i in range(len(arr2)):
            res.extend([arr2[i]] * index[arr2[i]])

        for num in sorted(arr1):
            if num not in arr2:
                res.append(num)

        return res
