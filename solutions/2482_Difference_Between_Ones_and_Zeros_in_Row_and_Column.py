class Solution:
    def onesMinusZeros(self, grid: list[list[int]]) -> list[list[int]]:
        rows = []
        for row in grid:
            countZero, countOne = 0, 0
            for item in row:
                if item == 0:
                    countZero += 1
                else:
                    countOne += 1
            rows.append((countZero, countOne))

        columns = []
        for col in range(len(grid[0])):
            countZero, countOne = 0, 0
            for row in range(len(grid)):
                if grid[row][col] == 0:
                    countZero += 1
                else:
                    countOne += 1

            columns.append((countZero, countOne))

        res = []
        for i in range(len(grid)):
            row = []
            for j in range(len(grid[0])):
                row.append(rows[i][1] - rows[i][0] + columns[j][1] - columns[j][0])
            res.append(row)

        return res
