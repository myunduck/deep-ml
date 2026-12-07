def area_change(matrix):
    # matrix: [[a, b], [c, d]]; the across arrow lands on [a, c],
    # the up arrow on [b, d]
    # return how many times areas get bigger (negative if flipped over)
    top, bottom = matrix
    (a, d), (b, c) = zip(top, bottom[::-1])
    return a*d - b*c

    pass
