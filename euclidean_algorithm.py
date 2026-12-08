while True: #loop is used so the numbers aren't the same
    try: #ask for the numbers to calculate the GCD, map is used so that the input is converted to integers, because it is recieved as a list of strings
        a,b=map(int, input('Introduce two different integers separated by a space: ').split())
        if a!=b: break
        else: print('Please enter two different numbers.')
    except ValueError:
        print('Introduce a valid input.')
    

if a>b:
    u=a
    v=b
else:
    u=b
    v=a

while True:
    d=u%v
    if d==0:
        print('The greatest common divisor of',a, 'and',b, 'is',v)
        break
    else:
        u=v
        v=d


