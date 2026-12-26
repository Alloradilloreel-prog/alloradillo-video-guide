import sys,subprocess,scene
a,b=8700,9525
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','25','-i','-','-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','toppa.mkv'],stdin=subprocess.PIPE)
for i in range(a,b):p.stdin.write(scene.fotogramma(i).tobytes())
p.stdin.close();print(p.wait())
