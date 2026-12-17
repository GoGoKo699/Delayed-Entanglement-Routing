"""Finite corroboration for the delayed matching switch memory law.
No numerical check is a substitute for the analytical proof.
"""
from itertools import product, combinations
import numpy as np

def all_matchings(v):
    if not v:
        yield ()
    else:
        a,*rest=v
        for b in rest:
            for m in all_matchings([x for x in rest if x!=b]):
                yield ((a,b),)+m

def components(n,matches):
    adj=[set() for _ in range(n)]
    for m in matches:
        for i,j in m: adj[i].add(j); adj[j].add(i)
    left=set(range(n)); cs=[]
    while left:
        q=[min(left)]; comp=set(q)
        for i in q:
            for j in adj[i]-comp:
                comp.add(j); q.append(j)
        left-=comp; cs.append(comp)
    return cs

def bell_algebra(n,m):
    ans=set()
    for vals in product(range(4),repeat=len(m)):
        p=[0]*n
        for v,(i,j) in zip(vals,m):p[i]=p[j]=v
        ans.add(tuple(p))
    return ans

def bell_basis(n,m):
    # Columns labelled by independent two-bit Bell labels on each edge.
    states=[]
    for labels in product(range(4),repeat=len(m)):
        v=np.zeros(1<<n,complex)
        for xs in product((0,1),repeat=len(m)):
            b=[0]*n; sign=1
            for x,label,(i,j) in zip(xs,labels,m):
                b[i]=x;b[j]=x^(label&1)
                sign*=(-1)**(x*((label>>1)&1))
            v[sum(x<<i for i,x in enumerate(b))]=sign/(2**(len(m)/2))
        states.append(v)
    return np.stack(states,axis=1)

rng=np.random.default_rng(3197); pairs=0; partial=0; numerical=0
for n in (2,4,6,8):
    ms=list(all_matchings(list(range(n))))
    test=list(combinations(ms,2)) if n<=6 else [tuple(ms[i] for i in rng.choice(len(ms),2,replace=False)) for _ in range(32)]
    # Include identical matching (zero quantum memory).
    test += [(ms[0],ms[0])]
    for m,t in test:
        cs=components(n,(m,t)); c=len(cs)
        common=bell_algebra(n,m)&bell_algebra(n,t)
        assert len(common)==4**c
        for p in common:
            assert all(len({p[i] for i in comp})==1 for comp in cs)
        pairs+=1
    for _ in range(20):
        fam=[ms[i] for i in rng.choice(len(ms),size=min(4,len(ms)),replace=False)]
        cs=components(n,fam)
        common=set.intersection(*(bell_algebra(n,m) for m in fam))
        assert len(common)==4**len(cs)
        for A in (set(i for i in range(n) if k>>i&1) for k in range(1<<n)):
            cA=sum(comp<=A for comp in cs)
            local=[p for p in common if all(v==0 or i in A for i,v in enumerate(p))]
            assert len(local)==4**cA
            assert len(A)-2*cA>=0
            partial+=1
    for m,t in test[:min(6,len(test))]:
        c=len(components(n,(m,t))); L=2**(n-2*c)
        P,Q=bell_basis(n,m),bell_basis(n,t)
        assert np.allclose(P.conj().T@P,np.eye(1<<n))
        ov=np.abs(P.conj().T@Q)**2
        assert np.allclose(np.max(ov),1/L)
        assert np.all((abs(ov)<1e-11)|(abs(ov-1/L)<1e-11))
        numerical+=1

for r in range(7):
    d=2**r
    e=np.zeros(d);e[0]=1
    plus=np.ones(d)/np.sqrt(d);psi=(e+plus)/np.linalg.norm(e+plus)
    expected=(1+1/np.sqrt(d))/2
    assert np.allclose(abs(e@psi)**2,expected)
    assert np.allclose(abs(plus@psi)**2,expected)
    # Pauli orbit of optimal intermediate vector is a normalized POVM.
    povm=np.zeros((d,d))
    for a,b in product(range(d),repeat=2):
        v=np.array([(-1)**((b&x).bit_count())*psi[x^a] for x in range(d)])
        povm+=np.outer(v,v)/d
    assert np.allclose(povm,np.eye(d))
print(f"PASS: {pairs} matching-pair algebra intersections; {partial} family/arrival-subset checks; {numerical} explicit Bell-basis overlap matrices; 7 Pauli-orbit POVMs and frontier fidelities.")
from math import factorial, prod
for n in (2,4,6,8):
    ms=list(all_matchings(list(range(n))))
    t=n//2
    G=np.array([[2.**(len(components(n,(m,q)))-t) for q in ms] for m in ms])
    assert np.allclose(G.sum(axis=1),factorial(t))
    assert len(ms)==prod(range(1,n,2))
    assert np.allclose(np.linalg.eigvalsh(G)[-1]/len(ms),factorial(t)/len(ms))
print("PASS: all-matchings Gram row-sum and zero-memory frontier at n=2,4,6,8.")
