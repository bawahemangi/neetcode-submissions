class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
  
        rows=len(matrix)
        cols=len(matrix[0])
        set_row=set()
        set_cols=set()
        for r in range(len(matrix)):
            for c in range(cols):
                if matrix[r][c]==0:
                    set_row.add(r)
                    set_cols.add(c)
                    

        for r in range(len(matrix)):
            for c in range(cols):
                if r in set_row:
                    matrix[r][c]=0
                if c in set_cols:
                    matrix[r][c]=0
                    
