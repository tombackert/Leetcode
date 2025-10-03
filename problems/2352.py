class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        rows = {}
        cols = {}
        for i in range(len(grid)):
            col = []
            row = grid[i]
            for j in range(len(grid)):
                col.append(grid[j][i])

            col = tuple(col)
            row = tuple(row)

            if col in cols:
                cols[col] += 1
            else:
                cols[col] = 1

            if row in rows:
                rows[row] += 1
            else:
                rows[row] = 1

        m = 0
        for key, r in rows.items():
            if key in cols:
                m += r * cols[key]

        return m
