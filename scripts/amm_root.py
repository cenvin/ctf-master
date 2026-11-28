import gmpy2
from gmpy2 import mpz, powmod, invert, gcd

def e_root(a, e, p):
    """返回一个 e 次根 x 使 x^e=a mod p；e素数且 e|p-1，a为e次剩余"""
    if a==0: return mpz(0)
    t=p-1; s=0
    while t%e==0:
        t//=e; s+=1
    d=invert(e,t)
    A=powmod(a,d,p)
    k=(e*d-1)//t
    beta=powmod(powmod(a,t,p),k,p)   # in order-e^s subgroup H
    # rho: generator of H (order e^s)
    g=mpz(2)
    while powmod(g,(p-1)//e,p)==1: g+=1
    rho=powmod(g,t,p)
    # discrete log beta = rho^u  (Pohlig-Hellman over e^s)
    u=mpz(0); rem=beta
    gen=powmod(rho,e**(s-1),p)   # order e
    for j in range(s):
        tgt=powmod(rem,e**(s-1-j),p)
        digit=mpz(0); val=mpz(1)
        while val!=tgt and digit<e:
            digit+=1; val=val*gen%p
        if digit>=e: raise ValueError('no dlog')
        u+=digit*(e**j)
        rem=rem*invert(powmod(rho,digit*e**j,p),p)%p
    # y^e=beta^{-1}: y=rho^v, e*v≡-u mod e^s
    negu=(-u)% (e**s)
    assert negu%e==0, ('not eres',negu%e)
    v=(negu//e)%(e**(s-1))
    y=powmod(rho,v,p)
    x=A*y%p
    return x

if __name__=='__main__':
    import json,re,random
    from sympy.ntheory import nthroot_mod
    facs=json.load(open('/root/ctf/work/factors.json'))
    e=mpz(113)
    # selftest on a few primes: encrypt a random z then recover
    for idx in [0,5,20,26]:
        p=mpz(int(facs[idx][0]))
        z=mpz(random.randint(2,int(p-1)))
        a=powmod(z,e,p)
        x=e_root(a,e,p)
        print('idx',idx,'ok',powmod(x,e,p)==a)
