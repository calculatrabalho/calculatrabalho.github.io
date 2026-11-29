import json, subprocess, wave, numpy as np, os, sys
S=os.path.dirname(os.path.abspath(__file__)); R=json.load(open(f'{S}/roteiros.json'))
SR=22050; os.makedirs(f'{S}/tts',exist_ok=True); os.makedirs(f'{S}/final',exist_ok=True)
def tts(txt,out):
    subprocess.run(['python3','-m','piper','-m',f'{S}/piper/pt_BR-faber-medium.onnx','--length-scale','0.92','-f',out],input=txt.encode(),check=True,capture_output=True)
def readwav(p):
    w=wave.open(p); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768; return a,w.getframerate()
def trim(a,thr=0.01):
    idx=np.where(np.abs(a)>thr)[0]; return a[max(0,idx[0]-200):idx[-1]+800] if len(idx) else a
def musica(dur,seed):
    sr=SR; t=np.arange(int(dur*sr))/sr; out=np.zeros_like(t)
    rng=np.random.default_rng(seed)
    prog=[[261.63,329.63,392.0],[220.0,261.63,329.63],[174.61,220.0,261.63],[196.0,246.94,293.66]]
    bar=2.4
    for i in range(int(dur/bar)+1):
        ch=prog[i%4]; s=int(i*bar*sr); e=min(len(t),int((i+1)*bar*sr)+int(0.6*sr))
        if s>=len(t): break
        tt=t[s:e]-t[s]; env=np.minimum(1,tt/0.5)*np.exp(-np.maximum(0,tt-bar)/0.3)
        for f in ch: out[s:e]+=0.10*env*(np.sin(2*np.pi*f/2*tt)+0.3*np.sin(2*np.pi*f*tt))
        # arpejo suave
        for k in range(8):
            ps=s+int(k*bar/8*sr); pe=min(len(t),ps+int(0.5*sr))
            if ps>=len(t): break
            f=ch[k%3]*(2 if k%4==3 else 1); tp=t[ps:pe]-t[ps]
            out[ps:pe]+=0.05*np.exp(-tp/0.18)*np.sin(2*np.pi*f*tp)
    # fade in/out
    fi=int(0.4*sr); fo=int(1.2*sr); out[:fi]*=np.linspace(0,1,fi); out[-fo:]*=np.linspace(1,0,fo)
    return out/np.max(np.abs(out))
rel=[]
for n,v in R.items():
    b=v['b']; dur=b[-1]; voz=np.zeros(int(dur*SR)+SR)
    for i,txt in enumerate(v['t']):
        p=f'{S}/tts/{n}_{i}.wav'; tts(txt,p); a,sr=readwav(p); a=trim(a)
        disp=b[i+1]-b[i]-0.3; L=len(a)/sr; tempo=1.0
        if L>disp:
            tempo=min(1.45,L/disp)
            q=f'{S}/tts/{n}_{i}_f.wav'; subprocess.run(['ffmpeg','-y','-v','error','-i',p,'-filter:a',f'atempo={tempo:.3f}',q],check=True)
            a,_=readwav(q); a=trim(a)
        st=int((b[i]+0.12)*SR); voz[st:st+len(a)]+=a
        rel.append((n,i,round(L,2),round(disp,2),round(tempo,2),round(len(a)/SR,2), 'ESTOURA' if len(a)/SR>disp+0.15 else ''))
    voz=voz[:int(dur*SR)]
    m=musica(dur,int(n))*0.10
    mix=voz*0.9+m; mix=mix/max(1e-6,np.max(np.abs(mix)))*0.89
    wv=f'{S}/tts/{n}_mix.wav'; w=wave.open(wv,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()
    subprocess.run(['ffmpeg','-y','-v','error','-i',f'{S}/orig/v{n}.mp4','-i',wv,'-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100','-c:a','aac','-b:a','160k','-ac','2','-shortest','-movflags','+faststart',f'{S}/final/v{n}_audio.mp4'],check=True)
for r in rel: print(*r)
