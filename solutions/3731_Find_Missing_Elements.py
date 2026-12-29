class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
        left, right = min(nums), max(nums)
        my_set = set(nums)
        ans = []

        for num in range(left, right + 1):
            if num not in my_set:
                ans.append(num)

        return ans
