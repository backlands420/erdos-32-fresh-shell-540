# Standard library only. Checks every witness in table_481_540.json (size = claimed F(N), covers 1..N) and that, for
# every N in 481..540, two independent exact searches give the same lower bound minE(N) + minO(N) = |witness|.
import json
def isprime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True
T={int(k):v for k,v in json.load(open('table_481_540.json')).items()}
B={r['N']:r for r in map(json.loads,open('logs/bnb_481_540.jsonl'))}
D={r['N']:r for r in map(json.loads,open('check_reviewer/blind/dfs_481_540.jsonl'))}
F={}
for N in range(481,541):
    C=T[N]; H=(N-1)//2
    assert len(set(C))==len(C) and all(0<=c<=H for c in C)
    assert all(any(isprime(m+c) for c in C) for m in range(1,N+1)), N
    b=B[N]; assert b['lb']==b['minE']+b['minO']==len(C)
    d=D[N]; assert d['E5']=='UNSAT' and d['O5']=='UNSAT'
    lbE=6 if d['E6']=='SAT' else 7; lbO=6 if d['O6']=='SAT' else 7   # DFS: E6 UNSAT => minE >= 7
    assert lbE+lbO==len(C)==b['minE']+b['minO'], N
    F[N]=len(C)
print('witnesses OK and both lower-bound methods agree for every N in 481..540')
print('F=12 for', [N for N in F if F[N]==12][0], '..', max(N for N in F if F[N]==12), '; F=13 at', [N for N in F if F[N]==13], '; F=14 for', [N for N in F if F[N]==14])
open('RESULT.txt','w').write('\n'.join('%d %d'%(N,F[N]) for N in sorted(F))+'\n')
