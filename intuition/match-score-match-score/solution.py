def match(taste, movie):
    # taste: how much you like each genre [action, romance, horror, comedy]
    # movie: how much of each genre the movie has
    # return one number: how much you'll enjoy it
    L = [taste, movie]
    P = zip(*L)
    A = 0
    for i in P:
        A += (i[0]*i[1])

    return A
    pass
