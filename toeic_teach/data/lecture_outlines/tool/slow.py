import subprocess,sys,time,os
from vids import A,B
done=lambda v:os.path.exists(v+'.md') and '## Answer' in open(v+'.md').read()
M=sys.argv[1].split(',');T=time.time();L=float(sys.argv[2])*60;i=0;fail={}
while time.time()-T<L and M:
    todo=[v for v in {**A,**B} if not done(v)]
    if not todo:break
    todo.sort(key=lambda v:(fail.get(v,0)//3, v not in A))
    v=todo[0];m=M[i%len(M)];i+=1
    try:o=subprocess.run([sys.executable,'one.py',v,m],capture_output=True,text=True,timeout=600).stdout.strip()
    except subprocess.TimeoutExpired:o='ERR timeout '+v
    print(int(time.time()-T),o[:260],flush=True)
    if not o.startswith('OK'):
        fail[v]=fail.get(v,0)+1
        if 'per day' in o:M.remove(m);continue
        time.sleep(130)
    else:time.sleep(15)
print('END',sum(map(done,{**A,**B})),'/',len({**A,**B}),'models left',M)
