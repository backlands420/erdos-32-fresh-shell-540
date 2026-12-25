import re,json
R={}
for l in open('/tmp/rev540/mine/all.txt'):
    m=re.match(r'N=(\d+) half=(\w) k=(\d) (\w+)',l); R[(int(m[1]),m[2],int(m[3]))]=m[4]
B={json.loads(l)['N']:json.loads(l) for l in open('/tmp/rev540/mat/logs/bnb_481_540.jsonl')}
T={int(k):v for k,v in json.load(open('/tmp/rev540/mat/table_481_540.json')).items()}
bad=[]
for N in range(481,541):
    mins={}
    for h in 'EO':
        assert R[(N,h,5)]=='UNSAT',(N,h)
        mins[h]=6 if R[(N,h,6)]=='SAT' else 7
    lb=mins['E']+mins['O']
    if lb!=len(T[N]) or (mins['E'],mins['O'])!=(B[N]['minE'],B[N]['minO']): bad.append((N,mins,len(T[N])))
print('bad',bad); print({N:(lambda: None)() for N in []})
import collections; print(collections.Counter(len(T[N]) for N in T))
