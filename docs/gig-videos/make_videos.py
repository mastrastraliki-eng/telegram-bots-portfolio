import sys, subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SS='/home/user/telegram-bots-portfolio/docs/screenshots/'
COV='/home/user/telegram-bots-portfolio/docs/gig-covers/'
B='/usr/share/fonts/opentype/inter/Inter-Bold.otf'; R='/usr/share/fonts/opentype/inter/Inter-Regular.otf'
W,H=1280,720
def bg():
    im=Image.new('RGB',(W,H)); d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/H; d.line([(0,y),(W,y)],fill=(int(30+40*t),int(22+18*t),int(60+70*t)))
    return im
def frame(shot,step,title,sub,out):
    im=bg(); d=ImageDraw.Draw(im)
    s=Image.open(SS+shot).convert('RGB'); h=640; w=int(s.width*h/s.height); s=s.resize((w,h),Image.LANCZOS)
    mask=Image.new('L',(w,h),0); ImageDraw.Draw(mask).rounded_rectangle([0,0,w,h],28,fill=255)
    sh=Image.new('RGBA',(w+60,h+60),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle([30,30,w+30,h+30],28,fill=(0,0,0,150)); sh=sh.filter(ImageFilter.GaussianBlur(18))
    x=W-w-110; y=40; im.paste(sh,(x-30,y-20),sh); im.paste(s,(x,y),mask)
    d.rounded_rectangle([80,170,80+d.textlength(step,font=ImageFont.truetype(B,26))+36,214],22,fill=(255,200,40))
    d.text((98,174),step,font=ImageFont.truetype(B,26),fill=(25,20,40))
    f=ImageFont.truetype(B,52); yy=240
    for line in title.split('\n'): d.text((80,yy),line,font=f,fill='white'); yy+=64
    f2=ImageFont.truetype(R,30); yy+=16
    for line in sub.split('\n'): d.text((80,yy),line,font=f2,fill=(190,200,255)); yy+=42
    im.save(out,quality=92)
def card(title,sub,out):
    im=bg(); d=ImageDraw.Draw(im); f=ImageFont.truetype(B,64); f2=ImageFont.truetype(R,34)
    yy=250
    for line in title.split('\n'):
        d.text(((W-d.textlength(line,font=f))/2,yy),line,font=f,fill='white'); yy+=80
    yy+=20
    for line in sub.split('\n'):
        d.text(((W-d.textlength(line,font=f2))/2,yy),line,font=f2,fill=(255,200,40)); yy+=48
    im.save(out,quality=92)
def cover(name,out):
    Image.open(COV+name).convert('RGB').resize((W,H),Image.LANCZOS).save(out,quality=92)
def build(name,items,dur=4.0,fade=0.6):
    files=[]
    for i,it in enumerate(items):
        p=f'{name}_{i}.jpg'
        if it[0]=='frame': frame(*it[1:],p)
        elif it[0]=='card': card(*it[1:],p)
        else: cover(it[1],p)
        files.append(p)
    args=['ffmpeg','-y']
    for p in files: args+=['-loop','1','-t',str(dur),'-i',p]
    fc=''; last='[0:v]'; off=dur-fade
    for i in range(1,len(files)):
        o=f'[v{i}]'; fc+=f'{last}[{i}:v]xfade=transition=fade:duration={fade}:offset={off:.2f}{o};'; last=o; off+=dur-fade
    fc+=f'{last}format=yuv420p[out]'
    args+=['-filter_complex',fc,'-map','[out]','-r','30','-c:v','libx264','-crf','20','-preset','medium',f'{name}.mp4']
    subprocess.run(args,check=True,capture_output=True)
end=('card','Message me before ordering','I reply fast and suggest the simplest\nsolution for your budget')
build('ai',[('cover','ai-support.jpg'),
 ('frame','ai-1-start.png','STEP 1','Customer opens\nyour bot','Greets in your brand voice'),
 ('frame','ai-2-answers.png','STEP 2','AI answers from\nyour FAQ, 24/7','Free AI model, no monthly OpenAI bill'),
 ('frame','ai-3-operator-chat.png','STEP 3','Hard question?\nHuman takes over','Operator replies right in Telegram'),
 ('frame','ai-4-handoff.png','STEP 4','Every chat and\nlead is saved','Nothing gets lost'), end])
build('booking',[('cover','booking.jpg'),
 ('frame','booking-1-choose-service.png','STEP 1','Client picks\na service','Your menu, prices and staff'),
 ('frame','booking-2-choose-time.png','STEP 2','Chooses a free\ntime slot','No double bookings'),
 ('frame','booking-3-review.png','STEP 3','Confirms\nin one tap','Name and phone collected'),
 ('frame','booking-4-booked.png','STEP 4','Booked, with\nreminders','Fewer no-shows'),
 ('frame','booking-5-admin.png','ADMIN','You see every\nbooking','Admin panel inside Telegram'), end])
build('leads',[('card','Telegram lead bot\n+ Google Sheets','Every request lands in your sheet'),
 ('frame','leads-1-choose-service.png','STEP 1','Client chooses\nwhat they need','Buttons, no typing'),
 ('frame','leads-2-qualify.png','STEP 2','Bot asks your\nquestions','Budget, deadline, contact'),
 ('frame','leads-3-sent.png','STEP 3','Request saved\nto Google Sheets','Instantly, with date and time'),
 ('frame','leads-4-manager.png','STEP 4','You get an alert\nin Telegram','Reply to the lead in seconds'), end])
