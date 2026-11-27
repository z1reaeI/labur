def row_sums(matrix):
    return [sum(row) for row in matrix]
def column_sums(matrix):
    if not matrix:
        return []
    return [sum(row[j] for row in matrix) for j in range(len(matrix[0]))]
