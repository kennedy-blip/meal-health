from math import gcd
LIMIT = 2**53 - 1

def rational(num, den=1):
    n, d = int(num), int(den)
    if d == 0: raise ValueError('ENGINE_INVALID_INPUT')
    if d < 0: n, d = -n, -d
    factor = gcd(abs(n), d); n //= factor; d //= factor
    if abs(n) > LIMIT or d > LIMIT: raise OverflowError('ENGINE_OVERFLOW')
    return {'num': str(n), 'den': str(d)}

def add(a,b): return rational(int(a['num'])*int(b['den'])+int(b['num'])*int(a['den']), int(a['den'])*int(b['den']))
def subtract(a,b): return rational(int(a['num'])*int(b['den'])-int(b['num'])*int(a['den']), int(a['den'])*int(b['den']))
def multiply(a,b): return rational(int(a['num'])*int(b['num']), int(a['den'])*int(b['den']))
def divide(a,b):
    if int(b['num']) == 0: raise ValueError('ENGINE_INVALID_INPUT')
    return rational(int(a['num'])*int(b['den']), int(a['den'])*int(b['num']))
def compare(a,b):
    v=int(a['num'])*int(b['den'])-int(b['num'])*int(a['den'])
    return (v>0)-(v<0)
def floor(a): return int(a['num'])//int(a['den'])
def scale(amount,base,target):
    if not 1<=base<=99 or not 1<=target<=99: raise ValueError('ENGINE_INVALID_INPUT')
    return multiply(amount,rational(target,base))
def display(a, style='kitchen'):
    n,d=int(a['num']),int(a['den'])
    if style=='decimal':
        scaled=(n*2000+d)//(2*d); sign='-' if scaled<0 else ''; scaled=abs(scaled)
        whole,frac=divmod(scaled,1000); tail=f'{frac:03d}'.rstrip('0')
        return sign+str(whole)+('.'+tail if tail else '')
    whole=floor(a); rem=subtract(a,rational(whole))
    for den in (2,3,4,6,8):
        num=(int(rem['num'])*den*2+int(rem['den']))//(2*int(rem['den']))
        if num>=den: continue
        c=rational(num,den); delta=subtract(rem,c)
        if abs(int(delta['num']))*100<=int(delta['den']):
            return ' '.join(x for x in (str(whole) if whole else '',f'{c["num"]}/{c["den"]}' if int(c['num']) else '') if x) or '0'
    return display(a,'decimal')
