def wrongness(forecast, actual):
    # forecast, actual: temperatures, one per day
    # return how wrong the forecast was (0 = perfect)
    a= 0  
    for i in range(len(forecast)):
        b = actual[i]-forecast[i]
        a += b **2

    return a / len(forecast)
    pass
