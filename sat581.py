import sys, itertools
from pysat.card import CardEnc, EncType
from pysat.formula import CNF
n,m,k=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
pairs=[(i,j) for i in range(n) for j in range(i+1,n)]
var={e:i+1 for i,e in enumerate(pairs)}
cnf=CNF(); top=len(pairs)
def add_card(lits,bound,geq=False):
    global top
    enc=CardEnc.atleast(lits=lits,bound=bound,top_id=top,encoding=EncType.seqcounter) if geq else CardEnc.equals(lits=lits,bound=bound,top_id=top,encoding=EncType.seqcounter)
    cnf.extend(enc.clauses); top=max(top,enc.nv)
add_card([var[e] for e in pairs],m)
for a,b,c in itertools.combinations(range(n),3):
    cnf.append([-var[(a,b)],-var[(a,c)],-var[(b,c)]])
# degree >=2
for i in range(n):
    add_card([var[(min(i,j),max(i,j))] for j in range(n) if j!=i],2,geq=True)
need=m-k
for mask in range(1<<(n-1)):
    same=[var[e] for e in pairs if ((mask>>e[0])&1)==((mask>>e[1])&1)]
    add_card(same,need,geq=True)
cnf.nv=top
cnf.to_file(f"sat581_n{n}.cnf")
print(n,"vars",top,"clauses",len(cnf.clauses))
