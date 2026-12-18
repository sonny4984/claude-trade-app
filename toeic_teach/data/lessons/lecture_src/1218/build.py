import json,subprocess,os
S=json.load(open('scenes.json'));L=[]
for i,s in enumerate(S):
    subprocess.run(['python3','../tts/tts.py',s['say'],f'a{i}.mp3'],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-i',f'f{i}.png','-i',f'a{i}.mp3','-af','apad=pad_dur=0.8','-c:v','libx264','-tune','stillimage','-pix_fmt','yuv420p','-r','10','-c:a','aac','-b:a','128k','-shortest',f'seg{i}.mp4'],check=True)
    L.append(f"file seg{i}.mp4")
open('list.txt','w').write('\n'.join(L))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','list.txt','-c','copy','lecture_1218.mp4'],check=True)
