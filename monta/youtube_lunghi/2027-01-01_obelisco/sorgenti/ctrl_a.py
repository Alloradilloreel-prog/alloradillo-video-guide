import comp
_ORIG=comp.a; _seen=set()
def _a(k,w=None,n=0,d=0.,_O=_ORIG,_S=_seen):
    if w is not None:
        q=comp.nz(w)[-1]; L=[x for x,_ in comp.R[k]['parole'] if x.startswith(q)]
        if len(L)>n and L[n]!=q and (k,w,n) not in _S: _S.add((k,w,n)); print(k,repr(w),n,'->',L[n])
    return _O(k,w,n,d)
comp.a=_a
import scene
