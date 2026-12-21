"""Three exact Z^d families. Coordinates are ordered; d does not imply physical dimension."""
from dataclasses import dataclass
from itertools import product
from math import prod
from .scalar import fib
SIZE=12
COORD=96
MAX_SITES=4096
WORK=1_000_000

def point(values,d=None):
    if type(values) not in (tuple,list) or not 1<=len(values)<=SIZE or (d is not None and len(values)!=d):
        raise ValueError("DIMENSION")
    if any(type(x) is not int or abs(x)>COORD for x in values): raise ValueError("COORDINATE_LIMIT")
    return tuple(values)

def _basis(n):
    return (fib(n-1),fib(n))

def _contract(weights,bases):
    row=list(weights)
    for a,b in reversed(bases):
        row=[a*row[i]+b*row[i+1] for i in range(0,len(row),2)]
    return row[0]

@dataclass(frozen=True,slots=True)
class Field:
    family:str
    dimension:int
    seeds:tuple=()
    def __post_init__(self):
        if self.family not in ("product","index-sum","seed-cube") or type(self.dimension) is not int or not 1<=self.dimension<=SIZE:
            raise ValueError("FIELD_SCHEMA")
        if type(self.seeds) is not tuple: raise ValueError("SEED_SHAPE")
        if self.family=="seed-cube":
            if len(self.seeds)!=1<<self.dimension or any(type(s) is not int or s.bit_length()>96 for s in self.seeds):
                raise ValueError("SEED_SHAPE_OR_LIMIT")
        elif self.seeds: raise ValueError("UNEXPECTED_SEEDS")
    def sample(self,coordinates):
        n=point(coordinates,self.dimension)
        if self.family=="index-sum": return fib(sum(n))
        if self.family=="product": return prod(fib(x) for x in n)
        return _contract(self.seeds,tuple(_basis(x) for x in n))
    def cube(self):
        return tuple(self.sample(p) for p in product((0,1),repeat=self.dimension))
    def slice(self, axes, fixed, lows, highs):
        if type(axes) not in (tuple,list) or not axes or len(set(axes))!=len(axes) or any(type(a) is not int or not 0<=a<self.dimension for a in axes):
            raise ValueError("SLICE_AXES")
        n=point(fixed,self.dimension)
        lo=point(lows,len(axes))
        hi=point(highs,len(axes))
        sides=tuple(y-x+1 for x,y in zip(lo,hi))
        if any(k<1 for k in sides) or prod(sides)>MAX_SITES or prod(sides)*(len(self.seeds) or self.dimension)>WORK:
            raise ValueError("TILE_BUDGET")
        output=[]
        for offsets in product(*(range(l,h+1) for l,h in zip(lo,hi))):
            cell=list(n)
            for axis,val in zip(axes,offsets): cell[axis]=val
            output.append((tuple(cell),self.sample(cell)))
        return sides,tuple(output)
    def permute(self, order):
        if type(order) not in (tuple,list) or any(type(a) is not int for a in order) or sorted(order)!=list(range(self.dimension)):
            raise ValueError("AXIS_PERMUTATION")
        if self.family!="seed-cube": return self
        seeds=[]
        for new in product((0,1),repeat=self.dimension):
            old=[0]*self.dimension
            for i,j in enumerate(order): old[j]=new[i]
            idx=0
            for bit in old: idx=2*idx+bit
            seeds.append(self.seeds[idx])
        return Field(self.family,self.dimension,tuple(seeds))

def seed_rank_2d(field):
    if field.dimension!=2: raise ValueError("NOT_MATRIX")
    a,b,c,d=field.cube()
    return 0 if not (a or b or c or d) else (1 if a*d==b*c else 2)

def report():
    p=Field("product",2)
    d=Field("index-sum",2)
    h=Field("seed-cube",2,(0,1,1,2))
    return {"authority":"none","classification":"EXACT_CHECKED_INSTANCE","experiments":{
        "B01":{"quadrants":[{"point":list(n),"value":str(p.sample(n))} for n in [(-2,-2),(-2,2),(2,-2),(2,2),(0,2)]]},
        "B02":{"product_at_2_2":str(p.sample((2,2))),"diagonal_at_2_2":str(d.sample((2,2))),"sum_four_collision":[[0,4],[2,2],[4,0]]},
        "B03":{"cube":[str(v) for v in h.cube()],"seed_rank":seed_rank_2d(h),"recovered_at_2_2":str(h.sample((2,2)))},
        "B08":{"stride_two":[str(d.sample((n,n))) for n in range(7)],"ordinary_recurrence_fails_at":2}}}
