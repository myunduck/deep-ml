def scores(movies, taste):
    score = []
    for row in movies:
        a = 0
        for i in range(len(row)):
            a += row[i]*taste[i]
        score.append(a)

    return score
    pass
