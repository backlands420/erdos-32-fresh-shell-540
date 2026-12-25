import itertools,subprocess
def isp(n): return n>1 and all(n%i for i in range(2,int(n**.5)+1))
bad=0;cnt=0
for N in range(5,61,3):
  H=(N-1)//2
  for h in 'EO':
    offs=list(range(0 if h=='E' else 1,H+1,2)); tg=list(range(3 if h=='E' else 4,N+1,2))
    for k in range(1,6):
      if k>len(offs): break
      b=any(all(any(isp(m+c) for c in S) for m in tg) for S in itertools.combinations(offs,k))
      o=subprocess.run(['./cov',str(N),h,str(k)],capture_output=True,text=True).stdout
      cnt+=1
      if (' SAT' in o)!=b or ('verified=0' in o): bad+=1; print('MISMATCH',N,h,k,b,o)
print('checked',cnt,'bad',bad)
