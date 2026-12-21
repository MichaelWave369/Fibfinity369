"""Exact signed Fibonacci via doubling, iteration, and 2x2 powers."""
LIMIT=4096
Q=((1,1),(1,0))
QI=((0,1),(1,-1))
I=((1,0),(0,1))
def bounded(n):
    if type(n) is not int or abs(n)>LIMIT: raise ValueError("INDEX_LIMIT")
    return n

def doubling(n):
    """Return nonnegative (F(n),F(n+1)) within internal one-step halo."""
    a,b=0,1
    for bit in bin(n)[2:]:
        c=a*(2*b-a)
        d=a*a+b*b
        a,b=(c,d) if bit=="0" else (d,c+d)
    return a,b

def fib(n):
    bounded(n)
    x,_=doubling(abs(n))
    return -x if n<0 and n%2==0 else x

def state(n):
    bounded(n)
    a,b=doubling(abs(n))
    if n>=0: return (b,a)
    return ((b-a) if n%2==0 else (a-b), -a if n%2==0 else a)

def mul(A,B):
    return tuple(tuple(A[r][0]*B[0][c]+A[r][1]*B[1][c] for c in range(2)) for r in range(2))

def apply(A,x):
    return tuple(r[0]*x[0]+r[1]*x[1] for r in A)

def determinant(A):
    return A[0][0]*A[1][1]-A[0][1]*A[1][0]

def power(n):
    bounded(n)
    base=QI if n<0 else Q
    n=abs(n)
    result=I
    while n:
        if n&1: result=mul(result,base)
        base=mul(base,base)
        n//=2
    return result

def _seed(seed):
    if type(seed) not in (tuple,list) or len(seed)!=2 or any(type(v) is not int or v.bit_length()>256 for v in seed):
        raise ValueError("SEED_LIMIT")
    return tuple(seed)

def move(seed,n):
    return apply(power(n),_seed(seed))

def trace(seed,n):
    bounded(n)
    if abs(n)>512: raise ValueError("TRACE_LIMIT")
    row=_seed(seed)
    history=[row]
    for _ in range(abs(n)):
        u,v=row
        row=(u+v,u) if n>=0 else (v,u-v)
        history.append(row)
    return tuple(history)

def iterative(n):
    bounded(n)
    a,b=1,0
    for _ in range(abs(n)):
        a,b=(a+b,a) if n>=0 else (b,a-b)
    return a,b

def values(lo,hi):
    bounded(lo); bounded(hi)
    if not lo<=hi<=lo+512: raise ValueError("RANGE_LIMIT")
    return tuple((n,fib(n)) for n in range(lo,hi+1))

def report():
    samples=list(range(-100,101))+[-4096,369,636,963,4096]
    same=all(state(n)==iterative(n)==apply(power(n),(1,0)) for n in samples)
    if not same: raise AssertionError("independent scalar paths disagree")
    checked=0
    for m in range(-20,21):
        for n in range(-20,21):
            if fib(m+n)!=fib(m)*fib(n+1)+fib(m-1)*fib(n): raise AssertionError("addition")
            checked+=1
    return {"classification":"EXACT_CHECKED_INSTANCE","authority":"none","experiments":{
       "A01":{"exact_comparisons":len(samples),"largest_index":LIMIT,"largest_bit_length":fib(LIMIT).bit_length()},
       "A02":{str(n):str(fib(n)) for n in (-6,-5,0,6)},
       "A03":{"inverse_orders":[mul(Q,QI),mul(QI,Q)],"mixed_powers_agree":mul(power(-5),power(8))==power(3)},
       "A04":{"addition_cases":checked,"cassini_cases":sum(fib(n+1)*fib(n-1)-fib(n)**2==(1 if n%2==0 else -1) for n in range(-100,101))},
       "A05":{"length_squared_before":"1","length_squared_after":"2","determinants":[determinant(power(n)) for n in range(-6,7)]}}}
