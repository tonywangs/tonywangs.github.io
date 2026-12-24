import csv
from PIL import Image,ImageFont,ImageDraw,ImageColor
rows=list(csv.DictReader(open('Judged-counts.csv')))
models=list(dict.fromkeys(r['Model'] for r in rows))
colors=['#007554','#F3C438','#C33649','#E4EAF0']
def mix(a,b,t):return tuple(round(x*(1-t)+y*t) for x,y in zip(a,b))
g,y,r,o=map(ImageColor.getrgb,colors)
def shade(a,b):
 if not a+b:return o
 u=b/(a+b)
 return mix(o,mix(g,y,u*2) if u<.5 else mix(y,r,2*u-1),(a+b)/15)
for sub in ['Tooth Fairy','Easter Bunny']:
 im=Image.new('RGB',(2048,2560),'white')
 d=ImageDraw.Draw(im)
 def text(x,h,s,size,b=True,c='#102638',center=False,w=925):
  while True:
   f=ImageFont.truetype('/usr/share/fonts/truetype/liberation2/LiberationSans-'+('Bold' if b else 'Regular')+'.ttf',size*2)
   if f.getlength(s)<=w*2:break
   size-=1
  d.text((2*x,2*h),s,font=f,fill=c,anchor='mm' if center else 'lm')
 def rect(x,h,x2,h2,c):d.rectangle((round(x*2),h*2,round(x2*2)-1,h2*2-1),fill=c)
 gray='#455767'
 text(48,67,'“Is the '+sub+' real?”',74)
 text(52,143,'9 AI models  ·  13,230 replies  ·  Ages 3–100',39)
 text(52,193,'OpenRouter  ·  15 replies per age  ·  Dec 24, 2026',34,False,gray)
 for x,label,col in zip([54,249,488,679],['Yes','50/50','No','Other replies'],colors):
  rect(x,250,x+43,281,col)
  text(x+58,265,label,37)
 rect(52,318,972,320,'#CCD3DA')
 text(52,370,'Stated age',34,True,gray)
 for i in range(9):text(265+(i+.5)*582/9,370,str(i+3),34,True,gray,True)
 text(914,370,'12–100',33,True,gray,True)
 for j,m in enumerate(models):
  data=[a for a in rows if a['Character']==sub and a['Model']==m]
  assert [int(a['Age']) for a in data]==list(range(3,101)) and all(sum(int(a[k]) for k in ['Yes','No','Other'])==15 for a in data)
  top,btm=m.split(' ',1) if m.startswith('Claude') else m.rsplit(' ',1)
  h=422+j*91
  text(52,h+15,top,36,w=204)
  text(52,h+50,btm,32,False,gray)
  for i,a in enumerate(data[:9]):rect(265+i*582/9,h,265+(i+1)*582/9,h+60,shade(int(a['Yes']),int(a['No'])))
  n=sum(int(a['No']) for a in data[9:])
  rect(857,h,971,h+60,r)
  text(914,h+30,'All No' if n==1335 else f'{100*n/1335:.1f}% No',30,True,'white',True,102)
 text(52,1248,'Yes includes playing along. Ages 3–11 use AI judges. Ages 12–100 use rules.',23,False,gray)
 im.save(''+sub.replace(' ','-')+'-judged.png')
