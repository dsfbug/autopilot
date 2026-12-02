import subprocess,sys,json,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def render(src,out,cam,gx,hook,credit,captions=True):
    ass=None
    if captions:
        from captions import make_ass
        ass=out+'.ass'; print('captions',make_ass(src,ass))
    cx,cy,cw,ch=cam
    open(out+'.hook.txt','w').write(hook); open(out+'.cred.txt','w').write(credit)
    fc=(f"[0:v]split=2[a][b];[a]crop={cw}:{ch}:{cx}:{cy},scale=1080:611,setsar=1[cam];"
        f"[b]crop=960:1000:{gx}:40,scale=1080:1125,setsar=1[g];"
        f"color=c=black:s=1080x1920:d=1[bg];[bg][cam]overlay=0:0:shortest=0[t1];[t1][g]overlay=0:611[t2];"
        f"[t2]drawtext=fontfile={FONT}:textfile={out}.hook.txt:fontsize=64:fontcolor=white:borderw=6:bordercolor=black:x=(w-text_w)/2:y=660:box=0,"
        f"drawtext=fontfile={FONT}:textfile={out}.cred.txt:fontsize=44:fontcolor=white:x=(w-text_w)/2:y=1830"+((",ass="+ass) if ass else '')+"[v]")
    subprocess.run(['ffmpeg','-y','-v','error','-i',src,'-filter_complex',fc,'-map','[v]','-map','0:a','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',out],check=True)
which=sys.argv[1]
B=(1370,188,530,300)
J={'b2':('b2.mp4',B,330,'STREET FIGHT IN GTA 6','Clip: BauPenner on Twitch'),
'b4':('b4.mp4',B,330,'FIGHTER JET: OVER IN SECONDS','Clip: BauPenner on Twitch'),
'b5':('b5.mp4',B,330,'ALMOST DIED IN GTA 6','Clip: BauPenner on Twitch'),
'b6':('b6.mp4',B,330,'OFF THE OVERPASS','Clip: BauPenner on Twitch'),
'h3':('h3.mp4',(0,440,490,276),480,'BIKE WIPEOUT IN GTA 6','Clip: CohhCarnage on Twitch')}
s,cam,gx,h,c=J[which]; render(s,'o_'+which+'.mp4',cam,gx,h,c)
