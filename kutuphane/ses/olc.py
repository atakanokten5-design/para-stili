import sys,json,wave,numpy as np
def rd(p):
    import subprocess; return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-f","f32le","-"],capture_output=True).stdout,np.float32).astype(float)
    w=wave.open(p); d=w.readframes(w.getnframes()); n=w.getsampwidth(); a=np.frombuffer(d,np.int16)/32768. if n==2 else np.frombuffer(d,np.float32).astype(float); return a.reshape(-1,w.getnchannels()).mean(1)
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
for n in sys.argv[1:]:
    try: v,m=rd(f'ses/{n}/audio/voice.wav'),rd(f'ses/{n}/audio/music.wav')
    except Exception as e: print(n,e); continue
    k=min(len(v),len(m)); v,m=v[:k],m[:k]; on=np.convolve(np.abs(v),np.ones(2400)/2400,'same')>.01; a=on&(np.convolve(np.abs(m),np.ones(2400)/2400,'same')>.002)
    print(n,'ses %.1f müzik %.1f fark %.1f'%(rms(v[on]),rms(m[a]),rms(v[on])-rms(m[a])))
