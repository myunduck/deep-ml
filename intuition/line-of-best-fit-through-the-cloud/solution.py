def best_slope(xs, ys):
    # xs, ys: the points, point i is (xs[i], ys[i])
    # return the slope of the line y = slope * x that fits them best
    xy_sum = 0
    xx_sum = 0

    for x, y in zip(xs, ys):
        xy_sum += x * y
        xx_sum += x * x

    return xy_sum / xx_sum
\
    pass
