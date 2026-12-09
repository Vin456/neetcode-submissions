class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        
        rows = len(matrix)
        cols = len(matrix[0])

        row_trac = [0 for _ in range(rows)]
        col_trac = [0 for _ in range(cols)]

        for i in range(rows):
            for j in range(cols):
                if matrix[i][j] == 0:
                    row_trac[i] = -1
                    col_trac[j] = -1
        
        for i in range(rows):
            for j in range(cols):
                if row_trac[i] == -1 or col_trac[j] == -1:
                    matrix[i][j] = 0
            

