import numpy as np

def rref(matrix):
    M = [row[:] for row in matrix]
    row_count = len(M)
    col_count = len(M[0])

    lead = 0 

    for r in range(row_count):
        if lead >= col_count:
            break

        i = r
        while M[i][lead] == 0:
            i += 1
            if i == row_count:
                i = r
                lead += 1
                if lead == col_count:
                    return M

        M[i], M[r] = M[r], M[i]

        pivot = M[r][lead]
        M[r] = [val / pivot for val in M[r]]

        for i in range(row_count):
            if i != r:
                lead_coeff = M[i][lead]
                M[i] = [M[i][j] - (M[r][j] * lead_coeff) for j in range(col_count)]
        lead += 1        
    return M
    pass
