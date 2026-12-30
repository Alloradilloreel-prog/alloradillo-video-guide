import sys,subprocess,scene
k,n=int(sys.argv[1]),int(sys.argv[2]);N=int(scene.FINE*25);a,b=N*k//n,N*(k+1)//n
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','25','-i','-','-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-threads','1',f'seg{k}.mkv'],stdin=subprocess.PIPE)
for i in range(a,b):
    p.stdin.write(scene.fotogramma(i).tobytes())
    if i%500==0:print(k,i-a,b-a,flush=True)
p.stdin.close();print('fine',p.wait(),flush=True)
