class Solution:
    def sortPeople(self, names: list[str], heights: list[int]) -> list[str]:
        hash_map = {}

        for name, height in zip(names, heights):
            hash_map[height] = name

        heights.sort()
        sorted_names = []
        for height in heights:
            sorted_names.append(hash_map[height])
        
        return sorted_names[::-1]
