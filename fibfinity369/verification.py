"""Cross-representation finite challenge, not a theorem checker."""
from itertools import product
from .scalar import apply, fib, iterative, power, state
from .lattice import Field
from .evidence import sha

def represent(lo=-120,hi=120):
    if type(lo) is not int or type(hi) is not int or not -4000<=lo<=hi<=4000 or hi-lo>1024:
        raise ValueError("REPRESENTATION_BUDGET")
    scalar=[]
    for n in range(lo,hi+1):
        reference=state(n)
        if (apply(power(n),(1,0)),iterative(n))!=(reference,reference):
            raise ValueError("SCALAR_METHODS_DIFFER")
        scalar.append([n,*map(str,reference)])
    p=Field("product",2)
    d=Field("index-sum",2)
    h=Field("seed-cube",2,p.cube())
    plane=[(x,y,str(p.sample((x,y)))) for x,y in product(range(-6,7),repeat=2)
           if p.sample((x,y))==h.sample((x,y))]
    if len(plane)!=169 or p.sample((2,2))==d.sample((2,2)):
        raise ValueError("PRODUCT_OR_NEGATIVE_CONTROL")
    return {"schema":"fibfinity369.representations.v1","evidence":"EXACT_CHECKED_INSTANCE","authority":"none",
            "scope":{"scalar_signed_interval":[lo,hi],"plane_radius":6},"scalar_cases":len(scalar),
            "scalar_sha256":sha(scalar),"equivalent_plane_cases":len(plane),"plane_sha256":sha(plane),
            "refuted_product_equals_diagonal":{"point":[2,2],"product":"1","diagonal":"3"},
            "limitation":"finite test, not universal proof"}

def main():
    from .evidence import canonical
    print(canonical(represent()).decode("ascii"))

if __name__=="__main__": main()
