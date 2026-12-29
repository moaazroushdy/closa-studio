#!/usr/bin/env python3
"""Closa Motion Explainer engine — animated components only, NO static scenes.
Spec JSON -> 1080x1920 mp4. Every frame: moving gradient blobs, parallax dots,
bobbing characters, count-up numbers, growing bars, kinetic captions."""
import json, math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W,H,FPS=1080,1920,30
NAVY=(14,27,51); YEL=(255,197,49); TEAL=(25,194,184); RED=(255,59,48); GRN=(34,197,94); WHT=(255,255,255); INK=(16,24,40)
FB="/usr/share/fonts/truetype/noto/NotoKufiArabic-Bold.ttf"
FR="/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf"
def font(s,b=True): return ImageFont.truetype(FB if b else FR,max(8,int(s)))
def ease(t): return 1-(1-t)**3
def back(t):
    c=1.70158; t=min(t,1); return 1+(c+1)*(t-1)**3+c*(t-1)**2
def lerp(a,b,t): return a+(b-a)*t

_BGCACHE={}
def bg(d,img,t,seed=0):
    key=int(t*2)%8
    if key not in _BGCACHE:
        base=Image.new("RGB",(W,H),NAVY); bd=ImageDraw.Draw(base)
        for y in range(0,H,8):
            k=y/H; bd.rectangle([0,y,W,y+8],fill=(int(lerp(10,24,k)),int(lerp(20,44,k)),int(lerp(44,86,k))))
        glow=Image.new("RGB",(W,H),(0,0,0)); gd=ImageDraw.Draw(glow)
        tt=key/2
        for i,(cx,cy,r,col) in enumerate([(200,350,340,(0,60,90)),(900,700,380,(70,45,0)),(500,1600,420,(0,70,60))]):
            x=cx+math.sin(tt*0.5+i*2+seed)*90; y=cy+math.cos(tt*0.4+i)*70
            gd.ellipse([x-r,y-r,x+r,y+r],fill=col)
        _BGCACHE[key]=Image.blend(base,glow.filter(ImageFilter.GaussianBlur(90)),0.45)
    img.paste(_BGCACHE[key],(0,0)); d=ImageDraw.Draw(img)
    for i in range(46):
        x=(i*173+ t*(14+i%5*7))%(W+40)-20; y=(i*311+math.sin(t+i)*16)%H
        r=2+i%4; d.ellipse([x-r,y-r,x+r,y+r],fill=(120,170,230))
    return d

def text(d,xy,s,size,fill=WHT,anchor="mm",bold=True,stroke=0):
    d.text(xy,s,font=font(size,bold),fill=fill,anchor=anchor,stroke_width=stroke,stroke_fill=(0,0,0))

def card(d,box,fill=WHT,r=36):
    d.rounded_rectangle([box[0]+8,box[1]+14,box[2]+8,box[3]+14],r,fill=(0,0,0))
    d.rounded_rectangle(box,r,fill=fill)

def character(d,x,y,scale,t,kind,talk=0):
    bob=math.sin(t*7.8)*7*scale; y+=bob
    hood=YEL if kind=="owner" else TEAL
    # body
    d.rounded_rectangle([x-95*scale,y+40*scale,x+95*scale,y+300*scale],60*scale,fill=hood)
    # arm gesture
    ang=math.sin(t*6)*0.5 if talk else 0.15
    ax=x+95*scale+math.cos(ang)*110*scale; ay=y+110*scale-math.sin(ang)*110*scale-(60*scale if talk else 0)
    d.line([x+80*scale,y+120*scale,ax,ay],fill=hood,width=int(44*scale))
    d.ellipse([ax-26*scale,ay-26*scale,ax+26*scale,ay+26*scale],fill=(244,194,150))
    d.line([x-80*scale,y+120*scale,x-150*scale,y+230*scale+math.sin(t*7.8)*10],fill=hood,width=int(44*scale))
    # head
    d.ellipse([x-82*scale,y-130*scale,x+82*scale,y+50*scale],fill=(244,194,150))
    if kind=="analyst":  # hijab
        d.pieslice([x-98*scale,y-150*scale,x+98*scale,y+70*scale],180,360,fill=(120,70,200))
        d.rounded_rectangle([x-98*scale,y-60*scale,x-66*scale,y+90*scale],20*scale,fill=(120,70,200))
        d.rounded_rectangle([x+66*scale,y-60*scale,x+98*scale,y+90*scale],20*scale,fill=(120,70,200))
    else:
        d.pieslice([x-84*scale,y-140*scale,x+84*scale,y+10*scale],180,360,fill=(40,30,25))
    blink=1 if (t%3.2)<0.12 else 0
    for ex in (-32,32):
        if blink: d.line([x+(ex-14)*scale,y-42*scale,x+(ex+14)*scale,y-42*scale],fill=INK,width=int(6*scale))
        else: d.ellipse([x+(ex-11)*scale,y-56*scale,x+(ex+11)*scale,y-28*scale],fill=INK)
    mo=14*scale if talk and math.sin(t*16)>0 else 4*scale
    d.arc([x-34*scale,y-30*scale,x+34*scale,y+26*scale],15,165,fill=INK,width=int(6*scale))
    if talk: d.ellipse([x-16*scale,y+2*scale,x+16*scale,y+2*scale+mo],fill=(150,60,60))

def hook_pill(d,s,t):
    sc=back(min(t*2.2,1)); w=620*sc
    d.rounded_rectangle([450-w/2,300,450+w/2,420],60,fill=RED)
    if sc>0.6: text(d,(450,362),s,64)

def captions(d,words,t,dur):
    if not words: return
    per=dur/len(words); i=min(int(t/per),len(words)-1)
    grp=" ".join(words[max(0,i-1):i+2])
    pop=1+0.10*math.exp(-((t-i*per)*6))
    d.rounded_rectangle([140,990,940,1085],46,fill=(0,0,0)); text(d,(540,1040),grp,int(58*pop),stroke=3)

def metric_card(d,x,y,w,label,val,unit,col,t,delay=0):
    p=ease(max(0,min((t-delay)*2.2,1)))
    if p<=0: return
    yy=y+(1-p)*90
    card(d,[x,yy,x+w,yy+230])
    text(d,(x+w/2,yy+52),label,44,fill=(90,100,120))
    text(d,(x+w/2,yy+145),f"{int(val*p):,}{unit}".replace(","," "),84,fill=col)

def scene_frame(sc,t,dur):
    img=Image.new("RGB",(W,H),NAVY); d=bg(ImageDraw.Draw(img),img,t,sc.get("seed",0))
    zoom=1+0.035*(t/dur)  # continuous camera push
    hook_pill(d,sc["hook"],t)
    typ=sc["type"]
    if typ=="hook_contrast":
        character(d,300,820,1.05,t,"owner",talk=1); character(d,760,840,0.95,t,"analyst")
        metric_card(d,90,1180,420,sc["a"][0],sc["a"][1],sc["a"][2],GRN,t,0.2)
        metric_card(d,570,1180,420,sc["b"][0],sc["b"][1],sc["b"][2],RED,t,1.4)
        if t>2.6:
            s=back(min((t-2.6)*2.5,1)); text(d,(540,1520),sc["verdict"],int(96*s),fill=RED,stroke=5)
    elif typ=="dashboard":
        character(d,250,780,0.9,t,"analyst",talk=1)
        p=ease(min(t*1.6,1)); x=lerp(1150,470,p)
        card(d,[x,560,x+540,1240])
        text(d,(x+270,640),"لوحة الأرقام",52,fill=INK)
        for i,(lab,val,col) in enumerate(sc["rows"]):
            col=tuple(col)
            yy=760+i*150; text(d,(x+270,yy),lab,42,fill=(90,100,120))
            pulse=1+0.06*math.sin(t*9) if col==RED else 1
            text(d,(x+270,yy+62),val,int(72*pulse),fill=col)
    elif typ=="chain":
        character(d,540,700,0.85,t,"analyst",talk=1)
        for i,step in enumerate(sc["steps"]):
            p=back(max(0,min((t-i*0.9)*2.4,1)))
            if p<=0: continue
            y=1080+i*185; w=760*p
            card(d,[540-w/2,y,540+w/2,y+140],fill=(255,240,220) if i<3 else (255,220,220))
            text(d,(540,y+72),step,48,fill=INK)
            if i<3 and t>i*0.9+0.5:
                ay=y+140+((t*140)%40); d.polygon([(520,ay),(560,ay),(540,ay+34)],fill=YEL)
    elif typ=="leak":
        character(d,300,800,0.95,t,"owner"); character(d,770,820,0.9,t,"analyst",talk=1)
        # clock
        cx,cy,r=540,1330,150; d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=WHT,outline=RED,width=14)
        a=t*2.4; d.line([cx,cy,cx+math.sin(a)*105,cy-math.cos(a)*105],fill=RED,width=13)
        d.line([cx,cy,cx+math.sin(a/12)*70,cy-math.cos(a/12)*70],fill=INK,width=10)
        metric_card(d,290,1560,500,sc["a"][0],sc["a"][1],sc["a"][2],RED,t,0.4)
    elif typ=="comparison":
        for i,(lab,views,sales,col) in enumerate(sc["sides"]):
            col=tuple(col)
            x=90+i*500; card(d,[x,560,x+440,1420])
            text(d,(x+220,650),lab,50,fill=INK)
            p=ease(min(t*1.1,1))
            text(d,(x+220,800),f"{int(views*p):,}",76,fill=col); text(d,(x+220,875),"مشاهدة",42,fill=(90,100,120))
            bh=340*p*(sales/max(s[2] for s in sc["sides"]))
            d.rounded_rectangle([x+140,1330-bh,x+300,1330],24,fill=col)
            text(d,(x+220,1390),f"{int(sales*p)} بيعة",58,fill=col)
        character(d,540,1620,0.62,t,"analyst",talk=1)
    elif typ=="checklist":
        character(d,540,680,0.8,t,"analyst",talk=1)
        for i,item in enumerate(sc["items"]):
            p=back(max(0,min((t-i*0.85)*2.6,1)))
            if p<=0: continue
            y=1030+i*200; card(d,[140,y,940,y+160])
            d.ellipse([800,y+35,890,y+125],fill=GRN); text(d,(845,y+82),"✓",64)
            text(d,(430,y+82),item,int(44*p),fill=INK)
    elif typ=="cta":
        character(d,320,850,1.0,t,"owner",talk=1); character(d,740,850,0.95,t,"analyst",talk=1)
        s=back(min(t*1.8,1)); card(d,[540-400*s,1220,540+400*s,1520],fill=YEL)
        if s>0.6:
            text(d,(540,1320),sc["cta"],72,fill=INK); text(d,(540,1430),sc["sub"],52,fill=INK)
        for i in range(26):  # confetti sparkles
            x=(i*211+t*120)%W; y=(i*167+t*260)%900+250
            text(d,(x,y),"✦",34,fill=[YEL,TEAL,GRN][i%3])
    captions(d,sc.get("caption_words",[]),t,dur)
    if zoom>1.001:
        nw,nh=int(W*zoom),int(H*zoom); img=img.resize((nw,nh)).crop(((nw-W)//2,(nh-H)//2,(nw-W)//2+W,(nh-H)//2+H))
    return img

def render(spec,out):
    scenes=spec["scenes"]; total=sum(s["dur"] for s in scenes)
    tmpdir="/tmp/motion_"+os.path.basename(out).split(".")[0]; os.makedirs(tmpdir,exist_ok=True)
    # voice per scene via gTTS if available
    audios=[]
    for i,sc in enumerate(scenes):
        ap=f"{tmpdir}/voice{i}.mp3"
        try:
            from gtts import gTTS; gTTS(sc["voice"],lang="ar").save(ap); audios.append(ap)
        except Exception as e:
            print("TTS fail",e); audios.append(None)
    proc=subprocess.Popen(["ffmpeg","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),
        "-i","-","-c:v","libx264","-pix_fmt","yuv420p","-crf","19",f"{tmpdir}/silent.mp4"],
        stdin=subprocess.PIPE,stderr=subprocess.DEVNULL)
    for sc in scenes:
        for f in range(int(sc["dur"]*FPS)):
            proc.stdin.write(scene_frame(sc,f/FPS,sc["dur"]).tobytes())
    proc.stdin.close(); proc.wait()
    # concat voices with scene timing + synth bed/sfx ticks
    inputs=[]; filt=[]; t0=0
    for i,(sc,ap) in enumerate(zip(scenes,audios)):
        if ap and os.path.exists(ap):
            inputs+=["-i",ap]
            filt.append(f"[{len(inputs)//2}:a]atempo=1.18,adelay={int(t0*1000)}|{int(t0*1000)}[a{i}]")
        t0+=sc["dur"]
    bed=f"sine=frequency=196:duration={total}"
    cmd=["ffmpeg","-y","-i",f"{tmpdir}/silent.mp4"]+inputs+["-f","lavfi","-i",bed]
    n=len([a for a in audios if a])
    mix="".join(f"[a{i}]" for i in range(n))+f"[{n+1}:a]amix=inputs={n+1}:duration=longest:weights="+" ".join(["1"]*n+["0.05"])+"[out]"
    cmd+=["-filter_complex",";".join(filt+[mix]),"-map","0:v","-map","[out]","-c:v","copy","-c:a","aac",out]
    subprocess.run(cmd,check=True,stderr=subprocess.DEVNULL)
    print(out,total,"s")

if __name__=="__main__":
    render(json.load(open(sys.argv[1])),sys.argv[2])
