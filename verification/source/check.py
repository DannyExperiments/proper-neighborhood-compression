from itertools import combinations, product
from collections import Counter
from functools import lru_cache

def graphs(n):
    V = tuple(range(n))
    for e in product((0,1), repeat=n*(n-1)//2):
        N = [{v} for v in V]
        for (u,v), yes in zip(combinations(V, 2), e):
            if yes: N[u].add(v); N[v].add(u)
        R = set(V); O = [None]*n
        while R:
            v = min(R, key=lambda w:(len(N[w]&R), w))
            O[v] = N[v]&R
            R.remove(v)
        yield (V, N, O)

def scheme(V,N,O):
    t = max(map(len,O))-1
    @lru_cache(None)
    def pack(F):
        ans=[]; used=set()
        for u in V:
            if F < O[u] and not (O[u]-F)&used:
                ans.append(u); used.update(O[u]-F)
        return ans
    def identify(v,M,F):
        m=min(M&N[v])
        return m, None if m in O[v] else sorted(O[m]-{m}).index(v)
    def encode(P,M,c):
        for p in sorted(P):
            if c in O[p]:
                return frozenset({p}), (), ('easy',sorted(O[p]).index(c))
        F=P; negative=[]; actions=[]
        while True:
            L=pack(F)
            if O[c]==F:
                actions.append(('target',sorted(F).index(c)))
                break
            good=next((j for j,v in enumerate(L) if not M&N[v]),None)
            if good==0:
                actions.append(('first',)); break
            if good is not None:
                m,b=identify(L[good-1],M,F)
                negative.append(m); actions.append(('successor',m,b)); break
            v=next(v for v in L if (O[v]&O[c])-F)
            a=min((O[v]&O[c])-F)
            m,b=identify(v,M,F)
            negative.append(m)
            actions.append(('continue',m,b,sorted(O[v]-F).index(a)))
            F=F|{a}
        saved=tuple(sorted(set(negative)))
        assert len(negative)<=t+1-len(P)
        return P,saved,tuple((a[0],saved.index(a[1]),*a[2:]) if a[0] in ('successor','continue') else a for a in actions)
    def decode(P,M,actions):
        if actions[0]=='easy':
            return sorted(O[next(iter(P))])[actions[1]]
        F=P
        for tag,*params in actions:
            if tag=='target': return sorted(F)[params[0]]
            L=pack(F)
            if tag=='first': return L[0]
            m=M[params[0]]
            k=params[1]
            if k is None: v=next(w for w in L if m in O[w]-F)
            else: v=sorted(O[m]-{m})[k]
            if tag=='successor': return L[L.index(v)+1]
            assert tag=='continue'
            F=F|{sorted(O[v]-F)[params[2]]}
        raise AssertionError("no stopping instruction")
    return t,encode,decode

dist=Counter(); branches=Counter()
for V,N,O in graphs(5):
    t,encode,decode=scheme(V,N,O)
    for c in V:
        for I in product((0,1),repeat=len(V)):
            P=frozenset(v for v,b in zip(V,I) if b and v in N[c])
            M=frozenset(v for v,b in zip(V,I) if b and v not in N[c])
            p,m,bits=encode(P,M,c)
            assert p<=P and set(m)<=M and len(p)+len(m)<=t+1
            ans=N[decode(p,m,bits)]
            assert P<=ans and not M&ans
            dist[t]+=1
            branches.update(['easy'] if bits[0]=='easy' else [a[0] for a in bits])
assert sum(dist.values())==163840
assert set(branches)=={'easy','target','first','successor','continue'}
print(f"{sum(dist.values()):,} exact encoder/decoder checks; by degeneracy: {sorted(dist.items())}")
print("All five modes exercised:", dict(branches))
