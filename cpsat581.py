import sys, itertools
from ortools.sat.python import cp_model
def solve(n,m,k,timelimit=120):
    # exists triangle-free graph n vertices m edges maxcut<=k ?
    model=cp_model.CpModel()
    pairs=[(i,j) for i in range(n) for j in range(i+1,n)]
    x={e:model.NewBoolVar(f"x{e}") for e in pairs}
    model.Add(sum(x.values())==m)
    for a,b,c in itertools.combinations(range(n),3):
        model.Add(x[(a,b)]+x[(a,c)]+x[(b,c)]<=2)
    # degree ordering symmetry breaking
    deg=[sum(x[(min(i,j),max(i,j))] for j in range(n) if j!=i) for i in range(n)]
    for i in range(n-1): model.Add(deg[i]>=deg[i+1])
    # every partition: uncut >= m-k
    need=m-k
    for mask in range(1<<(n-1)):
        same=[x[e] for e in pairs if ((mask>>e[0])&1)==((mask>>e[1])&1)]
        model.Add(sum(same)>=need)
    solver=cp_model.CpSolver()
    solver.parameters.max_time_in_seconds=timelimit
    solver.parameters.num_search_workers=1
    st=solver.Solve(model)
    print(n,m,k,solver.StatusName(st),flush=True)
    if st in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        print([e for e in pairs if solver.Value(x[e])])
    return st
if __name__=="__main__":
    solve(int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]) if len(sys.argv)>4 else 120)
