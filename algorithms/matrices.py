def shape(matrix):
    if not matrix:return (0,0)
    width=len(matrix[0])
    if any(len(row)!=width for row in matrix):raise ValueError("ragged matrix")
    return len(matrix),width

def transpose(matrix):
    rows,cols=shape(matrix)
    return [[matrix[i][j] for i in range(rows)] for j in range(cols)]

def diagonal_sum(matrix,secondary=False):
    rows,cols=shape(matrix)
    if rows!=cols:raise ValueError("square matrix required")
    return sum(matrix[i][cols-1-i if secondary else i] for i in range(rows))
