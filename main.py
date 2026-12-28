"""Procurement Spend and Supplier Risk Analytics - synthetic learning project (stdlib only)."""
import math, random, statistics
random.seed(42)

def clean(x):
    vals=[float(v) for v in x if v is not None] or [0.0]
    return {"mean":round(statistics.mean(vals),4),"n":len(vals),"missing_rate":round(1-len(vals)/max(len(x),1),4)}

def score(x):
    vals=[float(v) for v in x] or [0.0]
    return {"score":round(1/(1+math.exp(-statistics.mean(vals))),4),"spread":round(statistics.pstdev(vals),4) if len(vals)>1 else 0.0}

def monitor(x):
    vals=[float(v) for v in x] or [0.0]
    return {"alerts":sum(1 for v in vals if abs(v)>2.5),"alert_rate":round(sum(1 for v in vals if abs(v)>2.5)/len(vals),4)}

def demo():
    data=[random.gauss(0.4,1.0) for _ in range(200)]
    return {k:globals()[k](data) for k in FUNCS}
FUNCS=['clean', 'score', 'monitor']
if __name__=="__main__":
    print(demo())
