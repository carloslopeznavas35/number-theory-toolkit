import re


#input parsing
def parse_side(side):
    if not side:
        raise ValueError('empty side')
    coef, const = 0, 0
    for term in re.findall(r'[+-]?[^+-]+', side):
        if 'x' in term:
            number = term.replace('x', '').replace('*', '')
            if term.count('x') != 1 or number not in ('', '+', '-') and not re.fullmatch(r'[+-]?\d+', number):
                raise ValueError('bad term: ' + term)
            coef += -1 if number == '-' else 1 if number in ('', '+') else int(number)
        else:
            if not re.fullmatch(r'[+-]?\d+', term):
                raise ValueError('bad term: ' + term)
            const += int(term)
    return coef, const


def parse_equation(text):
    """Return (a, b, c, m) for a*x + b ≡ c (mod m). Raises ValueError if invalid."""
    text = text.lower().replace('≡', '=').replace('==', '=').replace('−', '-')

    # modulus: accepts 'mod 7', '(mod 7)', 'mod(7)', 'modulo 7'
    mod_match = re.search(r'\(?\s*mod(?:ulo)?\s*\(?\s*([+-]?\d+)\s*\)?\s*\)?\s*$', text)
    if not mod_match:
        raise ValueError('The modulus was not found. Write it at the end, e.g. "(mod 7)".')
    m = int(mod_match.group(1))
    body = text[:mod_match.start()].replace(' ', '')

    if body.count('=') != 1:
        raise ValueError('The equation must contain exactly one "=" (or "≡").')
    left, right = body.split('=')

    a_l, b_l = parse_side(left)
    a_r, b_r = parse_side(right)
    return a_l - a_r, b_l, b_r, m   # a*x + b ≡ c   (everything with x moved to the left)

#extended Euclides algorithm
#function to be exported (without checkings)
#returns x, y such that  gcd(a,b) = (a)*(x) + (b)*(y)   (a and b must be integers greater than 0)
def extended_euclidean(a, b):

    #variables definition
    d=0
    x=0
    y=1
    z=0
    L=[0]

    #remember if the first number is the bigger one, to return the factors in the same order
    a_is_bigger = a>b

    #reorganitation of the variables
    if a>b:
        d=b
    else:
        d=a
        a=b

    #if the smaller number divides the bigger one the gcd is the smaller number: d = (d)*(1) + (a)*(0)
    if a%d==0:
        x=1
        y=0

    else:
        #euclides algorithm
        while a%d!=0:
            L.append(a)
            b=a%d
            a=d
            d=b

        #finding the decomposition and bezout's factors
        b=L.pop()
        x=(d-b)//a

        while L[-1]!=0:
            z=x
            x=y
            y=(L[-1]-a)//b
            a=b
            b=L.pop()
            x=x-y*z
            y=z

    #at this point x is the factor of the smaller number and y the factor of the bigger one
    if a_is_bigger:
        return y, x
    else:
        return x, y
    
# solving
def solve(a, b, c, m):
    m = abs(m)
    c = (c - b) % m          # now:  a*x ≡ c (mod m)
    a = a % m

    g, inv, _ = extended_euclidean(a, m)   # a*inv + m*_ = g = gcd(a, m)

    if c % g != 0:
        return ('none',)
    if m == 1 or g == m:      # a ≡ 0 (mod m) and c ≡ 0 (mod m): every integer works
        return ('all',)

    # divide everything by g -> coprime case, the inverse comes from Bézout's coefficient
    n = m // g
    r = ((c // g) * (inv % n)) % n
    return ('ok', r, n)


#  main
def main():
    print('Modular equations calculator')
    print('Enter a linear equation such as:  3x + 2 = 5 (mod 7)   or   4x ≡ 6 mod 10')
    print('Type "q" to quit.\n')

    while True:
        text = input('Equation: ').strip()
        if text.lower() in ('q', 'quit', 'exit'):
            break
        if not text:
            continue
        try:
            a, b, c, m = parse_equation(text)
            if m == 0:
                raise ValueError('The modulus cannot be 0.')
        except ValueError as err:
            print('Invalid input:', err, '\n')
            continue

        result = solve(a, b, c, m)
        if result[0] == 'none':
            print('The equation has no solution.\n')
        elif result[0] == 'all':
            print('Every integer is a solution (x ≡ any integer).\n')
        else:
            _, r, n = result
            print(f'x ≡ {r} mod({n})\n')


if __name__ == '__main__':
    main()
