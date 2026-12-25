# independent witness + log consistency check
import json,sys
D='/tmp/rev540/mat/'
L=2000; sv=bytearray([1])*L; sv[0]=sv[1]=0
for i in range(2,L):
    if sv[i]:
        for j in range(i*i,L,i): sv[j]=0
T={int(k):v for k,v in json.load(open(D+'table_481_540.json')).items()}
claim={int(l.split()[0]):int(l.split()[1]) for l in open(D+'RESULT.txt')}
B={}; 
for l in open(D+'logs/bnb_481_540.jsonl'):
    r=json.loads(l); assert r['N'] not in B; B[r['N']]=r
DF={}
for l in open(D+'check_reviewer/blind/dfs_481_540.jsonl'):
    r=json.loads(l); assert r['N'] not in DF; DF[r['N']]=r
assert sorted(T)==list(range(481,541))==sorted(B)==sorted(DF)==sorted(claim)
want=lambda N:12 if N<=529 else (13 if N==530 else 14)
for N in range(481,541):
    C=T[N];H=(N-1)//2
    assert all(isinstance(c,int) for c in C)
    assert len(set(C))==len(C) and min(C)>=0 and max(C)<=H,N
    assert all(any(sv[m+c] for c in C) for m in range(1,N+1)),N
    assert len(C)==claim[N]==want(N),N
    b=B[N]; assert b['lb']==b['minE']+b['minO']==b['ub']==len(C),N
    assert len(b['C'])==b['ub']
    bc=b['C']; assert len(set(bc))==len(bc) and min(bc)>=0 and max(bc)<=H and all(any(sv[m+c] for c in bc) for m in range(1,N+1)),N
    if sorted(bc)!=sorted(C): print('bnb C differs from table at',N)
    d=DF[N]; assert d['E5']=='UNSAT' and d['O5']=='UNSAT'
    lE=6 if d['E6']=='SAT' else 7; lO=6 if d['O6']=='SAT' else 7
    assert (lE,lO)==(b['minE'],b['minO']),(N,lE,lO,b)
    # witness parity split consistency: even count >= minE, odd count >= minO
    ne=sum(1 for c in C if c%2==0); no=len(C)-ne
    assert ne>=b['minE'] and no>=b['minO'],N
print('all witness/log checks OK')
for N in (529,530,531,540): print(N,B[N]['minE'],B[N]['minO'],DF[N])
