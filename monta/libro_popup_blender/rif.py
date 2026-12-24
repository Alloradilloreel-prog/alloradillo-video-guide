import sys;sys.argv=['x','no'];src=open('/tmp/pop/scena.py').read().split("if __name__")[0]
__file__='/tmp/pop/scena.py';exec(src)
import shutil
for n in [712,720,724,732,736,744,748,756,760,768,772,780,784,792,796,804,808,816,820,828,832]:
    f=f'/tmp/pop/R/{n:05d}.jpg'
    if not os.path.exists(f):fai(n/FPS,f)
