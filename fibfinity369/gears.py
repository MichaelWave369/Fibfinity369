"""Factored tensor actions; last coordinate varies fastest."""
from dataclasses import dataclass
from time import perf_counter_ns
from statistics import median
from .scalar import Q,QI,power
from .lattice import point
MAX_WORK=300_000

def _data(data):
    if type(data) is not tuple or len(data)<2 or len(data)>4096 or len(data)&(len(data)-1):
        raise ValueError("TENSOR_SHAPE")
    if any(type(v) is not int or v.bit_length()>8192 for v in data):
        raise ValueError("TENSOR_BITS")
    return len(data).bit_length()-1

def contraction(data,axis,A):
    d=_data(data)
    if type(axis) is not int or not 0<=axis<d: raise ValueError("AXIS")
    s=1<<(d-axis-1)
    result=list(data)
    for block in range(0,len(data),2*s):
        for j in range(block,block+s):
            u,v=data[j],data[j+s]
            result[j]=A[0][0]*u+A[0][1]*v
            result[j+s]=A[1][0]*u+A[1][1]*v
    out=tuple(result)
    _data(out)
    return out

def coordinate(data,coords):
    d=_data(data)
    coords=point(coords,d)
    if len(data)*d>MAX_WORK: raise ValueError("TENSOR_WORK")
    for i,n in enumerate(coords):
        if n: data=contraction(data,i,power(n))
    return data

def trace(data,word):
    d=_data(data)
    if type(word) not in (tuple,list) or len(word)>512 or len(word)*len(data)>MAX_WORK: raise ValueError("PATH_BUDGET")
    ends=[0]*d
    log=[]
    for item in word:
        if type(item) not in (tuple,list) or len(item)!=2: raise ValueError("STEP")
        i,s=item
        if type(i) is not int or not 0<=i<d or type(s) is not int or s not in (-1,1):
            raise ValueError("STEP")
        log.append((i,s))
        ends[i]+=s
        if abs(ends[i])>96: raise ValueError("PATH_DISPLACEMENT_LIMIT")
        data=contraction(data,i,Q if s==1 else QI)
    return {"state":data,"displacement":tuple(ends),"inverse":tuple((i,-s) for i,s in reversed(log))}

def permute(data,order):
    d=_data(data)
    if type(order) not in (list,tuple) or any(type(i) is not int for i in order) or sorted(order)!=list(range(d)):
        raise ValueError("PERMUTATION")
    result=[0]*len(data)
    for old,value in enumerate(data):
        new=0
        for axis in order: new=(new<<1)|((old>>(d-axis-1))&1)
        result[new]=value
    return tuple(result)

def dense_reference(data,axis,sign=1):
    """Small independent matrix construction, not used for normal execution."""
    d=_data(data)
    if d>3 or type(axis) is not int or not 0<=axis<d or type(sign) is not int or sign not in (-1,1): raise ValueError("DENSE_LIMIT")
    A=Q if sign==1 else QI
    mask=1<<(d-1-axis)
    return tuple(sum(data[c]*(A[bool(r&mask)][bool(c&mask)] if (r|mask)==(c|mask) else 0)
                     for c in range(len(data))) for r in range(len(data)))

def report():
    case={}
    for d in (1,2,3,6,9):
        state=tuple(range(1<<d))
        n=tuple((1 if i%2 else -1) for i in range(d))
        path=tuple(enumerate(n))
        a=trace(state,path)
        b=trace(state,tuple(reversed(path)))
        if a["state"]!=b["state"] or a["state"]!=coordinate(state,n) or trace(a["state"],a["inverse"])["state"]!=state:
            raise AssertionError("tensor group-action instance")
        case[str(d)]={"entries":1<<d,"equal_routes":True,"inverse_roundtrip":True,"one_axis_determinant":(-1 if d==1 else 1)}
    return {"experiments":{"B04":case,"B05":{"dimensions":[1,2,3,6,9],"checks":"reverse word and normalized displacement"}},
            "authority":"none","classification":"EXACT_CHECKED_INSTANCE"}

def timings(reps=31):
    if type(reps) is not int or not 5<=reps<=201: raise ValueError("BENCHMARK_REPEATS")
    rows=[]
    for d in (1,2,3):
        vals=tuple(range(1<<d))
        p=lambda:contraction(vals,d-1,Q)
        q=lambda:dense_reference(vals,d-1)
        if p()!=q(): raise AssertionError("unequal benchmark work")
        for _ in range(3): p();q()
        results=[[],[]]
        for i in range(reps):
            for j in ((0,1) if i%2 else (1,0)):
                t=perf_counter_ns(); (p,q)[j](); results[j].append(perf_counter_ns()-t)
        rows.append({"dimension":d,"entries":len(vals),"repetitions":reps,
                     "factored_median_ns":median(results[0]),"dense_median_ns":median(results[1]),
                     "factored_minmax_ns":[min(results[0]),max(results[0])],"dense_minmax_ns":[min(results[1]),max(results[1])]})
    return rows
