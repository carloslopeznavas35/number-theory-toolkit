#variables definition
a=0
b=0
d=0
x=0
y=1
z=0
L=[0]

while True: #loop is used so the numbers aren't the same
    try: #ask for the numbers to calculate the GCD, map is used so that the input is converted to integers, because it is recieved as a list of strings
        a,b=map(int, input('Introduce two different integers separated by a space: ').split())
        if a!=b: break
        else: print('Please enter two different numbers.')
    except ValueError:
        print('Introduce a valid input.')

#reorganization of the variables
if a>b:
    d=b
else:
    d=a
    a=b

#euclidean algorithm
while a%d!=0:
    L.append(a)
    b=a%d
    a=d
    d=b

#finding the decomposition and bezout's factors
b=L.pop()
x=(d-b)/a

while L[-1]!=0:
    z=x
    x=y
    y=(L[-1]-a)/b
    a=b
    b=L.pop()
    x=x-y*z
    y=z

x=int(x)
y=int(y)

#final descomposition
print(d,' = (',b,')*(',y,') + (',a,')*(',x,')')
