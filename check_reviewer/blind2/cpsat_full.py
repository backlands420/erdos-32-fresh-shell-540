# full problem (no parity split), CP-SAT: is there C with |C|<=k covering 1..N?
import sys
from ortools.sat.python import cp_model
def isp(n): return n>1 and all(n%i for i in range(2,int(n**.5)+1))
N,k=int(sys.argv[1]),int(sys.argv[2]); H=(N-1)//2
m=cp_model.CpModel(); x=[m.NewBoolVar('x%d'%c) for c in range(H+1)]
for t in range(1,N+1): m.AddBoolOr([x[c] for c in range(H+1) if isp(t+c)])
m.Add(sum(x)<=k)
s=cp_model.CpSolver(); s.parameters.num_workers=4; s.parameters.max_time_in_seconds=float(sys.argv[3])
r=s.Solve(m); print(N,k,s.StatusName(r),round(s.WallTime(),1))
