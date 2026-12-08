#function to be exported (without checkings)
def euclidean_algorithm(a,b):
    if a>b:
        u=a
        v=b
    else:
        u=b
        v=a

    while True:
        d=u%v
        if d==0:
            break
        else:
            u=v
            v=d
    return v
