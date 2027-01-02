import subprocess,sys,os
from vids import A,B
v,m=sys.argv[1:3];q=open('q.txt').read().replace('전자기 유도, 패러데이 법칙, 렌츠 법칙, 발전기 원리',{**A,**B}[v])
r=subprocess.run([sys.executable,'/home/user/bradautomates/claude-video/skills/watch/scripts/watch.py','https://www.youtube.com/watch?v='+v,'--engine','gemini','--question',q,'--out-dir','.'],capture_output=True,text=True,env={**os.environ,'WATCH_GEMINI_MODEL':m}).stdout
if '## Answer' in r:open(v+'.md','w').write(r);print('OK',v,m)
else:print('ERR',v,m,next((l for l in r.splitlines() if l.startswith('- Gemini')),r[-200:])[:330])
