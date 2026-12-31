class Solution:
    def sortMatrix(self, grid: List[List[int]]) -> List[List[int]]:
        self.grid = grid

        for i in range(len(grid)):
            self.iterate(i, 0, True)

        for j in range(1, len(grid)):
            self.iterate(0, j, False)

        return self.grid

    def iterate(self, i: int, j: int, reverse: bool):
        arr = []
        l, m = i, j
        while(l < len(self.grid) and m < len(self.grid[0])):
            arr.append(self.grid[l][m])
            l += 1
            m += 1

        arr.sort(reverse=reverse)

        l, m = i, j
        for item in arr:
            self.grid[l][m] = item
            l += 1
            m += 1
