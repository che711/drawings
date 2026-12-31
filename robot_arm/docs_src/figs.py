# Figures of the PDF: SVG labels over the renders in img/. RU translates the labels.
import base64, io, math, os, re
import numpy as np
from proj import *
IMG=os.path.join(os.path.dirname(os.path.abspath(__file__)),'img','')
def b64(n): return 'data:image/png;base64,'+base64.b64encode(open(IMG+n,'rb').read()).decode()
INK='#1d2733'; ORG='#c85f14'; BLU='#1f62a5'; GRY='#66727f'; RED='#c0262d'
def svg(img,size,box,body,cls=''):
    x,y,w,h=box
    im=f'<image href="{b64(img)}" x="0" y="0" width="{size[0]}" height="{size[1]}"/>' if img else ''
    return f'<svg class="{cls}" viewBox="{x} {y} {w} {h}" xmlns="http://www.w3.org/2000/svg">{im}{body}</svg>'
def P(p): return f'{p[0]:.1f},{p[1]:.1f}'
def txt(x,y,s,size=15,anchor='start',fill=INK,w=400,halo=True):
    st=' paint-order="stroke" stroke="#fff" stroke-width="4" stroke-linejoin="round"' if halo else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" font-weight="{w}"{st}>{s}</text>'
def lead(label,lx,ly,tx,ty,anchor='start',size=16,sub=None,w=600):
    ex=lx-6 if anchor=='start' else lx+6
    o=f'<line x1="{ex}" y1="{ly-5}" x2="{tx}" y2="{ty}" stroke="{INK}" stroke-width="1.3"/><circle cx="{tx}" cy="{ty}" r="3.6" fill="{INK}"/>'
    o+=txt(lx,ly,label,size,anchor,INK,w)
    if sub: o+=txt(lx,ly+size*1.15,sub,size*.82,anchor,GRY)
    return o
def num(n,lx,ly,tx,ty,r=16):
    d=math.hypot(tx-lx,ty-ly); sx=lx+(tx-lx)*r/d; sy=ly+(ty-ly)*r/d
    return (f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{tx}" y2="{ty}" stroke="#fff" stroke-width="3.6"/><line x1="{sx:.1f}" y1="{sy:.1f}" x2="{tx}" y2="{ty}" stroke="{INK}" stroke-width="1.5"/>'
     f'<circle cx="{tx}" cy="{ty}" r="4" fill="{INK}" stroke="#fff" stroke-width="1.2"/><circle cx="{lx}" cy="{ly}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="1.6"/>'
     f'<text x="{lx}" y="{ly+6.6}" font-size="19" font-weight="700" text-anchor="middle" fill="{INK}">{n}</text>')
DEFS=f'''<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9z" fill="{INK}"/></marker>
<marker id="ar" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10z" fill="{RED}"/></marker></defs>'''
LANG='en'
RU={'two parallel fingers':'два параллельных пальца',
'printed':'печатная деталь','HLS3915M servo':'сервопривод HLS3915M','ST3215 servo':'сервопривод ST3215','not designed yet':'ещё не спроектировано','not designed yet ':'ещё не спроектирован',
'J5 offset link':'Звено смещения J5','J4 module':'Модуль J4','J3 module':'Модуль J3','J2 module':'Модуль J2','J5 module':'Модуль J5','J6 module':'Модуль J6','J1 module':'Модуль J1','Upper arm':'Плечо','Forearm':'Предплечье','Gripper':'Захват',
'Base stand':'Подставка','electronics inside':'внутри электроника','lies inside the stand':'лежит внутри подставки','ST3215 servo, 2:1 gears':'сервопривод ST3215, шестерни 2:1','Cover':'Крышка','on four screws':'на четырёх винтах','printed, with a cover':'печатное, с крышкой',
'upper window':'верхнее окно','lower window':'нижнее окно','to the wrist':'к запястью','from J2':'от J2','cover':'крышка','slots for cable ties':'прорези для стяжек','J3 spigot':'поясок для J3','J2 socket':'гнездо для J2','inserts for J3':'втулки для J3','inserts for the cover':'втулки для крышки','locating lip':'бортик под крышку',
'wheel, 34 teeth':'колесо, 34 зуба','pinion, 17 teeth':'шестерня, 17 зубьев','slot for the hub key':'паз под шпонку','cover screw':'винт крышки',
'J2 window':'окно J2','lower arm window':'нижнее окно плеча','upper arm window':'верхнее окно плеча','J2 module ':'Модуль J2','J2 cable window':'Окно кабеля J2','Emergency stop':'Аварийный стоп','wrist centre':'центр запястья',
'J4 axis':'ось J4','J1, J4, J6 axes':'оси J1, J4, J6','housing':'корпус','servo ST3215':'сервопривод ST3215','servo HLS3915M':'сервопривод HLS3915M','horn, screwed to the spline':'качалка на шлицах','bearing 6806':'подшипник 6806','bearing 6705':'подшипник 6705',
'spacer':'кольцо','output hub':'ступица','output flange, part of the servo':'фланец сервопривода','cable socket':'разъём кабеля','cable window 17 × 7':'окно кабеля 17 × 7','4 servo screws':'4 винта привода','4 link screws':'4 винта звена',
'cable window 14 × 19.5':'окно кабеля 14 × 19.5','servo socket':'разъём привода','cooling window':'окно охлаждения','second cable window':'второе окно кабеля','on the other side':'с другой стороны',
'J1 cable slot':'щель кабеля J1','J4 window':'окно J4','J5 window':'окно J5','J6 window':'окно J6','J3 window':'окно J3','tie slots':'прорези для стяжек',
'Computer':'Компьютер','ESP32 board':'Плата ESP32','5 A at most':'не больше 5 А','12 V adapter':'Адаптер 12 В','adapter 5264 to 1.25 mm':'переходник 5264 на 1.25 мм','current at rated load':'ток при номинальной нагрузке',
'8.5 A':'8.5 А','Remote stop':'Выносной стоп','button on a cable':'кнопка на кабеле','USB':'USB','Switch':'Выключатель','Relay':'Реле','cuts the servos':'для приводов','Stop button':'Кнопка стоп','on the stand':'на подставке','optional':'по желанию','through 5 V':'через 5 В',
'coil':'катушка','in the stand':'в подставке','+12 V':'+12 В','DATA':'DATA','two wires along the arm, 2.0 A':'два провода вдоль руки, 2.0 А','adapter without +12 V':'переходник без +12 В',
'ESP32 servo board':'Плата ESP32','for the servos':'управляет приводами','Relay and fuses':'Реле и предохранители','Raspberry Pi 5':'Raspberry Pi 5','optional, reserved space':'по желанию, место оставлено','Power switch':'Выключатель питания','Remote stop socket':'Гнездо выносного стопа','GX12, 2 pins':'GX12, 2 контакта',
'Fan space':'Место вентилятора','40 × 40 × 10':'40 × 40 × 10','Corner foot':'Угловая опора','Cable tie points':'Точки для стяжек','XT60 socket':'Гнездо XT60','12 V input':'вход 12 В','Raspberry Pi cables':'Кабели Raspberry Pi','USB cable of the board':'USB-кабель платы','Fan grille':'Решётка вентилятора',
'J1 cable':'Кабель J1','free loop, about 120 mm':'свободная петля, около 120 мм','Table clamp':'Струбцина','up to 45 mm':'столешница до 45 мм','J1 strap':'Хомут J1','rear':'сзади','front':'спереди','gripper':'захват','Tie slots':'Прорези для стяжек',
'in the stand or the control box':'в подставке или в блоке управления','on the body':'на корпусе','Folded':'Сложена','Stretched up':'Вытянута вверх','Stretched forward':'Вытянута вперёд','Folded, from above':'Сложена, вид сверху',
'500 without gripper':'500 без захвата','366 from the J1 axis':'366 от оси J1','Base cover':'Крышка основания','Leg':'Лапа','five, one screw each':'пять, по одному винту','Base body':'Корпус основания','holds only J1':'внутри только J1',
'J1 hub':'Ступица J1','J1 housing':'Корпус J1','lies in a saddle':'лежит в ложементе','Post for the cover':'Стойка крышки','four':'четыре','Pocket for the sensor board':'Карман платы датчика','Cable gland':'Кабельный ввод','M16 × 1.5':'M16 × 1.5',
'Cable to the arm':'Кабель к руке','Weipu SP21, 7 pins':'Weipu SP21, 7 контактов','USB port':'Порт USB','of the ESP32 board':'платы ESP32','5 V converter':'Преобразователь 5 В','Fan':'Вентилятор','optional ':'по желанию','Button body':'Корпус кнопки','emergency stop':'аварийный стоп','Socket for the arm cable':'Гнездо кабеля руки'}
PASS=re.compile(r'^(XT60|J[1-6]|ST3215|HLS3915M|ID \d|[\d.,+×Ø ]+|USB|DATA)$')
def tr(s):
    if LANG=='en': return s.strip()
    if s in RU: s=RU[s]
    elif re.match(r'^[\d.]+ A$',s): s=s[:-1]+'А'
    elif not PASS.match(s): raise KeyError('no Russian label: '+repr(s))
    return re.sub(r'(\d)\.(\d)',r'\1,\2',s)
_txt=txt
def txt(x,y,s,*a,**k): return _txt(x,y,tr(s),*a,**k)
def raw(x,y,s,*a,**k): return _txt(x,y,s,*a,**k)
def F(p): return (float(p[0]),float(p[1]))
def on(pr,p,label,lx,ly,anchor='start',size=26,sub=None):
    q=F(pr(p)); return lead(label,lx,ly,round(q[0],1),round(q[1],1),anchor,size,sub)
# --- Fig 1
def fig1():
    s=30; b=''
    b+=lead('J5 offset link',800,48,640,120,size=s,sub='printed')
    b+=lead('J4 module',905,150,795,165,size=s,sub='HLS3915M servo')
    b+=lead('J3 module',1080,330,960,340,size=s,sub='ST3215 servo')
    b+=lead('Upper arm',1125,520,955,548,size=s,sub='printed')
    b+=lead('Cover',1125,650,1000,640,size=s,sub='on four screws')
    b+=lead('J2 module',640,700,740,690,'end',s,'ST3215 servo, 2:1 gears')
    b+=lead('J1 module',1125,790,848,962,size=s,sub='lies inside the stand')
    b+=lead('Forearm',640,548,690,350,'end',s,'printed')
    b+=lead('J5 module',250,75,345,115,'end',s,'HLS3915M servo')
    b+=lead('J6 module',250,215,520,190,'end',s,'HLS3915M servo')
    b+=lead('Gripper',330,410,430,372,'end',s,'two parallel fingers')
    b+=lead('Emergency stop',330,900,405,985,'end',s)
    b+=lead('Base stand',330,1290,560,1110,'end',s,'electronics inside')
    return svg('hero.png',(1500,1500),(-80,10,1560,1360),b)
# --- Fig 2 axes
def axis(pr,p,q,label,lp,circ=None):
    a,b=F(pr(p)),F(pr(q)); o=''
    o+=f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#fff" stroke-width="7" opacity=".8"/><line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{RED}" stroke-width="3.2" stroke-dasharray="19 6 4 6"/>'
    if circ is not None:
        c,r=circ; d=np.array(q,float)-np.array(p,float); d/=np.linalg.norm(d)
        u=np.cross(d,[0,0,1]) if abs(d[2])<.9 else np.cross(d,[1,0,0]); u/=np.linalg.norm(u); v=np.cross(d,u)
        pl=' '.join(P(pr(np.array(c)+r*(math.cos(t)*u+math.sin(t)*v))) for t in np.linspace(.5,.5+math.radians(290),60))
        o+=f'<polyline points="{pl}" fill="none" stroke="#fff" stroke-width="7" opacity=".8"/><polyline points="{pl}" fill="none" stroke="{RED}" stroke-width="3.4" marker-end="url(#ar)"/>'
    return o+f'<g transform="translate({lp[0]:.1f},{lp[1]:.1f})"><rect x="-33" y="-26" width="66" height="43" rx="6" fill="{RED}"/><text x="0" y="6.5" font-size="31" font-weight="700" fill="#fff" text-anchor="middle">{label}</text></g>'
def fig2():
    b=DEFS; pr=left
    def L(p,dx,dy): q=F(pr(p)); return (q[0]+dx,q[1]+dy)
    z2=float(J2[2]); jy,jz=float(J3[1]),float(J3[2])
    b+=axis(pr,(0,0,268),(0,0,-58),'J1',L((0,0,-58),0,30),circ=((0,0,140),42))
    b+=axis(pr,(-75,0,z2),(125,0,z2),'J2',L((-75,0,z2),-38,10),circ=((-52,0,z2),27))
    b+=axis(pr,(-78,jy,jz),(125,jy,jz),'J3',L((-78,jy,jz),-38,10),circ=((-52,jy,jz),27))
    b+=axis(pr,nat((0,0,-205)),nat((0,0,-40)),'J4',L(nat((0,0,-205)),-30,4),circ=(nat((0,0,-188)),22))
    b+=axis(pr,WC+[-150,0,0],WC+[60,0,0],'J5',L(WC+[-150,0,0],-36,8),circ=(WC+[-122,0,0],26))
    b+=axis(pr,WC+[0,0,46],WC+[0,0,-128],'J6',L(WC+[0,0,46],0,-20),circ=(WC+[0,0,-104],34))
    w=F(pr(WC)); b+=f'<circle cx="{w[0]:.1f}" cy="{w[1]:.1f}" r="10" fill="#fff" stroke="{RED}" stroke-width="4"/>'
    b+=lead('wrist centre',1110,150,w[0]+9,w[1]-2,size=30)
    return svg('left.png',(1500,1500),(170,-20,1240,1480),b)
def dim(p,q,off,label,tx=0,ty=0,anchor='middle',size=25):
    p=np.array(p,float);q=np.array(q,float);o=np.array(off,float);a=p+o;b=q+o;n=o/(np.linalg.norm(o) or 1); s=''
    if np.linalg.norm(o)>0:
        for u,v in((p,a),(q,b)): s+=f'<line x1="{u[0]:.1f}" y1="{u[1]:.1f}" x2="{(v+n*7)[0]:.1f}" y2="{(v+n*7)[1]:.1f}" stroke="{INK}" stroke-width="1"/>'
    s+=f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{INK}" stroke-width="1.5" marker-start="url(#a)" marker-end="url(#a)"/>'
    m=(a+b)/2; return s+txt(m[0]+tx,m[1]+ty,label,size,anchor,INK,600)
def dot(p,c=RED): return f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="6.5" fill="#fff" stroke="{c}" stroke-width="2.8"/>'
GY=600+230*1200/512
def fig3():
    b=DEFS; j2=side(J2); j3=side(J3); wc=side(WC); j4p=side(nat((0,0,-136.6))); fl=side(tool((0,0,33.8)))
    b+=f'<line x1="250" y1="{GY:.1f}" x2="1060" y2="{GY:.1f}" stroke="{GRY}" stroke-width="1.6"/>'
    b+=dim(side((0,0,0)),j2,(325,0),'210',12,8,'start'); b+=dim(side((0,-86,0)),side((0,-86,79)),(-105,0),'79',-12,8,'end')
    d=j3-j2; n=np.array([-d[1],d[0]])/np.linalg.norm(d); b+=dim(j2,j3,n*(-1 if n[0]>0 else 1)*105,'120.1',-12,6,'end')
    f=wc-j4p; m=np.array([f[1],-f[0]])/np.linalg.norm(f); m=m if m[1]<0 else -m
    b+=dim(j4p,wc,m*78,'136.6',8,-12); b+=dim(j3,j4p,(-f/np.linalg.norm(f))*100,'52.2',12,4,'start'); b+=dim(wc,fl,(-85,0),'33.8',-10,8,'end')
    for p in (j2,j3,wc,j4p): b+=dot(p)
    b+=txt(j2[0]-14,j2[1]+28,'J2',25,'end',RED,700)+txt(j3[0]-14,j3[1]+24,'J3',25,'end',RED,700)+txt(wc[0]-4,wc[1]-16,'J5',25,'middle',RED,700)+txt(j4p[0]+14,j4p[1]-10,'J4 axis',23,'start',RED,700)
    return svg('side.png',(1200,1200),(190,30,910,1130),b)
def fig4():
    b=DEFS; x=lambda v:float(front((v,0,0))[0]); y=lambda z:float(front((0,0,z))[1])
    b+=f'<line x1="315" y1="{GY:.1f}" x2="895" y2="{GY:.1f}" stroke="{GRY}" stroke-width="1.6"/>'
    b+=f'<line x1="{x(0)}" y1="66" x2="{x(0)}" y2="1150" stroke="{RED}" stroke-width="2" stroke-dasharray="14 4 3 4"/>'+txt(x(0)+10,84,'J1, J4, J6 axes',23,'start',RED,700)
    z2,z3,zw=y(210),y(float(J3[2])),y(float(WC[2]))
    b+=dim((x(0),z2),(x(45),z2),(0,92),'45',0,-8)+dim((x(45),z2),(x(78),z2),(0,92),'33',0,-8)
    b+=dim((x(0),z3),(x(33),z3),(0,88),'33',0,-8)+dim((x(33),z3),(x(78),z3),(0,88),'45',0,-8)
    b+=dim((x(-67.3),zw),(x(0),zw),(0,-72),'67.3',-14,-10)
    return svg('front.png',(1200,1200),(300,30,610,1130),b)
# --- sections
def fig5():
    b=''
    for a in [(1,250,300,350,322),(2,250,560,440,560),(3,560,185,628,425),(4,640,185,689,285),(5,728,185,728,272),(6,816,185,770,285),(7,950,420,840,415),(8,950,360,790,364),(9,250,620,357,600),(10,250,522,332,520),(11,250,735,378,735),(12,950,540,862,545),(13,560,735,650,428)]: b+=num(*a)
    return svg('sec_st.png',(1200,1000),(215,160,770,630),b)
def fig6():
    b=''
    for a in [(1,240,300,342,335),(2,240,560,450,560),(3,560,195,621,390),(4,640,195,694,298),(5,732,195,732,288),(6,820,195,770,298),(7,960,430,760,430),(8,960,375,655,378),(9,240,640,362,650),(10,240,480,345,430),(11,240,717,374,717),(12,960,528,868,528)]: b+=num(*a)
    return svg('sec_hls.png',(1200,1000),(205,170,790,605),b)
def fig7():
    b=''
    b+=lead('housing',350,190,430,270,'end',20,w=500)+lead('servo ST3215',330,640,374,640,'end',20,w=500)+lead('horn, screwed to the spline',620,625,592,610,'start',20,w=500)
    b+=lead('bearing 6806',640,188,655,285,'end',20,w=500)+lead('spacer',735,240,708,296,'start',20,w=500)+lead('bearing 6806',790,275,765,310,'start',20,w=500)+lead('output hub',960,300,930,350,'start',20,w=500)
    return svg('exp_st.png',(1300,1000),(170-(90 if LANG=='ru' else 0),160,920+(90 if LANG=='ru' else 0),575),b)
def fig8():
    b=''
    b+=lead('housing',350,190,430,260,'end',20,w=500)+lead('servo HLS3915M',352,680,374,672,'end',20,w=500)+lead('output flange, part of the servo',560,640,515,600,'start',20,w=500)
    b+=lead('bearing 6705',640,188,660,285,'end',20,w=500)+lead('spacer',735,240,712,300,'start',20,w=500)+lead('bearing 6705',790,275,770,315,'start',20,w=500)+lead('output hub',960,300,930,350,'start',20,w=500)
    b+=lead('cable socket',345,590,395,628,'end',20,w=500)
    return svg('exp_hls.png',(1300,1000),(170-(90 if LANG=='ru' else 0),160,920+(90 if LANG=='ru' else 0),575),b)
def big(n,lx,ly,tx,ty,k=1.5):
    r=16*k; d=math.hypot(tx-lx,ty-ly); sx=lx+(tx-lx)*r/d; sy=ly+(ty-ly)*r/d
    return (f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{tx}" y2="{ty}" stroke="#fff" stroke-width="{3.6*k}"/><line x1="{sx:.1f}" y1="{sy:.1f}" x2="{tx}" y2="{ty}" stroke="{INK}" stroke-width="{1.5*k}"/>'
     f'<circle cx="{tx}" cy="{ty}" r="{4*k}" fill="{INK}" stroke="#fff" stroke-width="{1.2*k}"/><circle cx="{lx}" cy="{ly}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="{1.6*k}"/>'
     f'<text x="{lx}" y="{ly+6.6*k:.1f}" font-size="{19*k}" font-weight="700" text-anchor="middle" fill="{INK}">{n}</text>')
def fig_j2sec():
    b=''
    for a in [(1,300,60,430,126),(2,150,640,400,780),(3,960,560,587,600),(4,960,650,650,620),(5,520,60,640,230),(6,410,60,505,160),(7,960,120,740,160),(8,960,740,750,735),(9,960,40,760,90),(10,960,310,830,310),(11,150,250,427,308),(12,150,370,270,350),(13,730,1090,480,1085),(14,730,1210,570,1210)]: b+=big(*a)
    return svg('sec_j2.png',(1100,1300),(110,10,900,1260),b)
def fig_j2open():
    s=34; b=lead('wheel, 34 teeth',900,300,740,320,'start',s)+lead('slot for the hub key',900,430,715,392,'start',s)+lead('cover screw',900,585,775,583,'start',s)+lead('pinion, 17 teeth',900,740,735,730,'start',s)
    return svg('open_j2.png',(1100,1300),(290,95,990,850),b)
def fig_armc():
    s=33; b=lead('J3 spigot',800,90,690,130,'start',s)+lead('slots for cable ties',800,215,562,212,'start',s)+lead('upper window',800,330,540,320,'start',s,'to the wrist')
    b+=lead('cover',270,560,325,600,'end',s,'on four screws')+lead('J2 socket',900,680,800,720,'start',s)+lead('lower window',270,1010,570,925,'end',s,'from J2')
    return svg('arm_closed.png',(1100,1100),(0,50,1190,1000),b)
def fig_armo():
    s=33; b=lead('inserts for J3',800,150,615,214,'start',s)+lead('locating lip',800,460,628,430,'start',s)+lead('inserts for the cover',260,560,378,492,'end',s)+lead('J2 socket',900,690,810,690,'start',s)
    return svg('arm_open.png',(1100,1100),(-120,50,1310,1000),b)
def fig9():
    b=lead('cable window 17 × 7',215,560,325,520,'end',26)+lead('4 servo screws',215,440,268,466,'end',26)+lead('4 link screws',215,760,241,684,'end',26)
    return svg('win_st.png',(900,900),(-110,150,840,640),b)
def fig10():
    b=lead('cable window 14 × 19.5',700,520,520,420,'start',26)+lead('servo socket',640,150,482,345,'start',26)
    b+=lead('cooling window',150,170,380,215,'end',26)+lead('second cable window',150,300,270,320,'end',26,sub='on the other side')
    return svg('win_hls.png',(900,900),(-130,110,1130,655),b)
# --- base stand
def fig_top():
    s=30; b=''; T=lambda x,y,z=50:(x,y,z)
    b+=on(top,T(-67,0),'ESP32 servo board',50,520,'end',s,'for the servos')
    b+=on(top,T(-100,-50),'Emergency stop',50,800,'end',s)
    b+=on(top,T(-58,72),'Power switch',50,150,'end',s)
    b+=on(top,T(-30,72),'Remote stop socket',50,300,'end',s,'GX12, 2 pins')
    b+=on(top,T(8,79),'Fan space',1250,110,'start',s,'40 × 40 × 10')
    b+=on(top,T(46,67),'Cable tie points',1250,270,'start',s)
    b+=on(top,T(10,30),'J1 module',1250,420,'start',s)
    b+=on(top,T(60,-20),'Raspberry Pi 5',1250,620,'start',s,'optional, reserved space')
    b+=on(top,T(10,-55),'Relay and fuses',1250,800,'start',s)
    b+=on(top,T(95,-95),'Corner foot',1250,1000,'start',s)
    b+=txt(650,60,'rear',s,'middle',GRY)+txt(650,1050,'front',s,'middle',GRY)
    return svg('stand_top.png',(1300,1200),(-390,25,2080,1110),b)
PUR='#7a1fa2'
def line3(pr,pts,w=6): 
    q=' '.join(P(pr(x)) for x in spline(pts)); return f'<polyline points="{q}" fill="none" stroke="#fff" stroke-width="{w+6}" stroke-linecap="round" opacity=".85"/><polyline points="{q}" fill="none" stroke="{PUR}" stroke-width="{w}" stroke-linecap="round"/>'
LOOP=[win['slot'],(14,41,83),(35,50,95),(35,53,117),(13,47,122),(1,34,110),win['tie1']+[0,1,0]]
INTO=[win['tie1']+[0,1,0],(0,27.5,111),win['J2']]
def fig_rear():
    s=31; b=line3(rear,LOOP)+line3(rear,INTO)
    b+=on(rear,(-10,20,225),'J2 module',800,170,'start',s,'ST3215 servo, 2:1 gears')
    b+=on(rear,win['J2']+[4,0,0],'J2 cable window',400,410,'end',s)
    b+=on(rear,win['tie1']+[5.6,0,0],'Tie slots',400,490,'end',s)
    b+=on(rear,(33,49,106),'J1 cable',375,570,'end',s,'free loop, about 120 mm')
    b+=on(rear,(36,43,79),'J1 strap',260,670,'end',s)
    b+=on(rear,(35,89,36),'USB cable of the board',150,760,'end',s)
    b+=on(rear,(66,89,38),'Raspberry Pi cables',150,840,'end',s)
    b+=on(rear,(0,89,32),'Fan grille',695,1005,'end',s)
    b+=on(rear,(-115,-50,50),'Emergency stop',1130,560,'start',s)
    b+=on(rear,(-30,91,57),'Remote stop socket',1130,790,'start',s,'GX12, 2 pins')
    b+=on(rear,(-58,91,56),'Power switch',1130,890,'start',s)
    b+=on(rear,(-58,91,35),'XT60 socket',1130,970,'start',s,'12 V input')
    b+=on(rear,(-105,112,-40),'Table clamp',1130,1080,'start',s,'up to 45 mm')
    return svg('stand_rear.png',(1300,1300),(-330,120,2000,1140),b)
# --- cable route
def spline(pts,n=16):
    pts=[np.array(p,float) for p in pts]; pp=[2*pts[0]-pts[1]]+pts+[2*pts[-1]-pts[-2]]; out=[]
    for i in range(1,len(pp)-2):
        a,b_,c,d=pp[i-1:i+3]
        for t in np.linspace(0,1,n,endpoint=False): out.append(.5*((2*b_)+(-a+c)*t+(2*a-5*b_+4*c-d)*t*t+(-a+3*b_-3*c+d)*t**3))
    return out+[pts[-1]]
W=win; U=lambda x,y,z:(x,y,z+DZ)
SEG=[('board to J1',[W['board'],(-36,8,34),(-14,14,22),W['J1']]),
 ('J1 to slot',[W['J1'],(20,20,23),(31,26,42),(22,29,68),W['slot']]),
 ('loop J1',LOOP),
 ('into J2',INTO+[(-10,18,128),W['S2']]),
 ('out of J2',[W['S2'],(-6,18,130),W['J2'],(0,27.5,118),W['tie2']+[0,1,0]]),
 ('loop J2',[W['tie2']+[0,1,0],(10,47,129),(36,66,142),(62,61,167),(66,38,185),W['LW']]),
 ('inside the arm',[W['LW'],ua((70,6,-6)),ua((79,4,30)),ua((84,-4,75)),W['S3']]),
 ('J3 to the upper window',[W['S3'],ua((82,6,80)),ua((74,14,60)),W['UW'],W['UT']+[0,1,0]]),
 ('loop J3',[W['UT']+[0,1,0],(60,37,292),(47,56,318),(36,49,353),(31,20,376),W['J4+']]),
 ('J4 to J5',[W['J4-'],U(-46,-12,306),U(-52,-14,345),U(-40,-50,364),U(-62,-85,378),U(-76,-105,384),W['J5a']]),
 ('J5 to J6',[W['J5b'],U(-76,-126,316),U(-56,-104,308),U(-32,-94,332),W['J6b']]),
 ('J6 to gripper',[W['J6a'],U(-20,-176,346),U(-19,-172,322),W['grip']])]
def route(pr,hidden):
    under='';over=''
    for i,(n,p) in enumerate(SEG):
        pts=[pr(x) for x in spline(p)]; N=len(pts)-1; lo,hi=hidden.get(i,(0,0)); a,b=round(lo*N),round(hi*N)
        for u,v,h in((0,a,False),(a,b,True),(b,N,False)):
            if v<=u: continue
            q=' '.join(P(x) for x in pts[u:v+1])
            if h: under+=f'<polyline points="{q}" fill="none" stroke="{PUR}" stroke-width="5" stroke-linecap="round" stroke-dasharray="2 12"/>'
            else: over+=f'<polyline points="{q}" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" opacity=".85"/><polyline points="{q}" fill="none" stroke="{PUR}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
    return under+over
def tag(pr,k,s,lx,ly,anchor='start'): return on(pr,W[k],s,lx,ly,anchor,42)
def fig11():
    b=route(back_l,{0:(0,1),1:(0,1),3:(.25,1),4:(0,.72),6:(0,1),7:(0,.78),10:(0,1),11:(0,1)})
    b+=tag(back_l,'slot','J1 cable slot',330,1090,'end')+tag(back_l,'J2','J2 window',860,1010)+tag(back_l,'LW','lower arm window',420,930,'end')+tag(back_l,'UW','upper arm window',430,640,'end')
    b+=tag(back_l,'J4-','J4 window',870,560)+tag(back_l,'J5a','J5 window',1010,80,'end')
    return svg('back_l.png',(1500,1500),(-40,20,1330,1420),b)
def fig12():
    b=route(back_r,{0:(0,1),1:(0,1),3:(.25,1),4:(0,.72),6:(0,1),7:(0,.78),9:(0,1),10:(0,1),11:(0,1)})
    b+=tag(back_r,'J2','J2 window',960,1000)+tag(back_r,'LW','lower arm window',540,960,'end')+tag(back_r,'UW','upper arm window',830,640)+tag(back_r,'J4+','J4 window',960,420)
    return svg('back_r.png',(1500,1500),(60,20,1330,1420),b)
# --- schematics
NM=['J1','J2','J3','J4','J5','J6','Gripper']
def block(x,y,w,h,t,s='',fill='#fff',st=INK,size=16):
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{fill}" stroke="{st}" stroke-width="1.5"/>'
    n=len(s.split('|')) if s else 0
    o+=txt(x+w/2,y+(h/2-(3 if n<2 else 9) if s else h/2+5),t,size,'middle',INK,700,False)
    for i,l in enumerate(s.split('|') if s else []): o+=txt(x+w/2,y+h/2+(13 if n<2 else 7)+i*15,l,13,'middle',GRY,400,False)
    return o
G,V,D='#1d2733','#c0262d','#1f62a5'
def ln(c,sw,*p,dash=''): return f'<polyline points="{" ".join(f"{a},{b}" for a,b in p)}" fill="none" stroke="{c}" stroke-width="{sw}"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>'
def node(x,y,c): return f'<circle cx="{x}" cy="{y}" r="4" fill="{c}"/>'
def servo(x,y,n,i,w=84): return block(x,y,w,64,n,('ST3215' if i<3 else 'HLS3915M')+f'|ID {i+1}','#f3f6f9' if i<3 else '#fdf3ea')
def schemA():
    y=52; b=block(8,y-4,112,64,'Computer','USB')+block(156,y-4,120,64,'ESP32 board','5 A at most')+block(156,y+100,120,54,'12 V adapter','8.5 A')
    b+=ln(GRY,3,(120,y+28),(156,y+28))+ln(V,3,(207,y+100),(207,y+60))+ln(G,3,(225,y+100),(225,y+60)); x0=320; w=78; g=18
    for i,n in enumerate(NM):
        x=x0+i*(w+g); px=276 if i==0 else x-g
        for dy,c in((14,G),(28,V),(42,D)): b+=ln(c,2.6,(px,y+dy),(x,y+dy))
        b+=servo(x,y-4,n,i,w)
    b+=txt(x0+3*(w+g)-g/2,y-16,'adapter 5264 to 1.25 mm',14.5,'middle',ORG,600)
    for i,r in enumerate(['4.7','3.8','2.9','2.0','1.5','1.0','0.5']):
        x=x0+i*(w+g)-(22 if i==0 else g/2); b+=txt(x,y+82,r+' A',15,'middle',RED if float(r)>=1.5 and i!=2 else INK,700)
    b+=txt(x0-22,y+101,'current at rated load',14,'start',GRY)
    return svg(None,None,(0,18,1000,196),b,'sch')
def fuse(x,y,a): return f'<rect x="{x}" y="{y-12}" width="46" height="24" rx="12" fill="#fff" stroke="{V}" stroke-width="1.8"/>'+txt(x+23,y+5,a,13.5,'middle',INK,700,False)
def schemB():
    b=f'<rect x="146" y="14" width="336" height="368" rx="8" fill="#f6f7f9" stroke="#b9c2cc" stroke-width="1.4"/>'+txt(314,34,'in the stand or the control box',14,'middle',GRY,600,False)
    # +12 V input
    b+=ln(V,3.4,(124,80),(160,80))+ln(V,3.4,(268,80),(296,80))+ln(V,2.6,(280,80),(280,322),(296,322))+node(280,80,V)
    b+=block(8,50,116,60,'12 V adapter','8.5 A')+block(160,50,108,60,'Switch','XT60',size=13.5)
    # relay and feeds
    b+=ln(V,3.4,(404,66),(424,66))+ln(V,3.4,(404,96),(424,96))+block(296,50,108,60,'Relay','cuts the servos')
    b+=ln(V,3,(470,66),(530,66))+ln(V,3,(470,96),(506,96),(506,196),(962,196))+fuse(424,66,'5 A')+fuse(424,96,'3 A')
    # stop circuit
    b+=ln(ORG,2.4,(280,156),(124,156))+node(280,156,V)+ln(ORG,2.4,(124,184),(296,184))+ln(ORG,2.4,(350,146),(350,110))+txt(358,133,'coil',13.5,'start',ORG,600)
    b+=block(8,140,116,60,'Remote stop','button on a cable',st=ORG,size=14)+block(296,146,124,58,'Stop button','on the body',st=ORG)
    # Pi and board
    b+=ln(V,2.6,(280,250),(296,250))+node(280,250,V)+ln(V,2.6,(342,250),(356,250))+ln(V,2.6,(342,322),(356,322))+fuse(296,250,'3 A')+fuse(296,322,'1 A')
    b+=block(356,220,116,60,'Raspberry Pi 5','optional',size=14.5)+block(356,300,116,64,'ESP32 board')
    b+=ln(GRY,3,(124,350),(356,350))+block(8,320,116,60,'Computer','USB')
    # data
    b+=ln(D,2.8,(472,332),(494,332),(494,92),(530,92))
    X=[530,650,770]
    for i,x in enumerate(X):
        if i: b+=ln(V,3,(X[i-1]+84,66),(x,66))+ln(D,2.8,(X[i-1]+84,92),(x,92))
        b+=servo(x,48,NM[i],i)
    for x,r in((508,'2.7'),(632,'1.8'),(752,'0.9')): b+=txt(x,42,r+' A',14.5,'middle',INK,700)
    Y=246; X2=[890,770,650,530]
    b+=ln(D,2.8,(854,92),(914,92),(914,Y))
    for i,x in enumerate(X2):
        if i: b+=ln(D,2.8,(x+84,Y+40),(X2[i-1],Y+40))
        b+=ln(V,2.8,(x+64,196),(x+64,Y))+node(x+64,196,V)+servo(x,Y,NM[3+i],3+i)+txt(x+72,226,'0.5 A',14,'start',INK,700)
    b+=txt(560,186,'two wires along the arm, 2.0 A',14.5,'start',V,600)+txt(906,142,'adapter without +12 V',14.5,'end',ORG,600)
    b+=ln(V,3.4,(560,350),(596,350))+txt(604,355,'+12 V',14.5,'start',INK)+ln(D,2.8,(690,350),(726,350))+txt(734,355,'DATA',14.5,'start',INK)
    return svg(None,None,(0,6,1000,384),b,'sch')

# --- overall dimensions, round base and control box
from PIL import Image as _I
MM=1200/680.   # px per mm in the four dimension renders
def pic(n,x,y):   # cropped render placed so that pixel (0,0) of the full picture is at (x,y)
    a=_I.open(IMG+n); q=a.getchannel('A').getbbox(); c=a.crop(q); f=io.BytesIO(); c.save(f,'PNG')
    return f'<image href="data:image/png;base64,{base64.b64encode(f.getvalue()).decode()}" x="{x+q[0]:.1f}" y="{y+q[1]:.1f}" width="{c.width}" height="{c.height}"/>'
def fig_dims():
    Z=40; b=DEFS; G=1105.9; o=''
    def title(x,s): return txt(x,G+148,s,Z+2,'middle',INK,700)
    # folded
    x=-190; o+=pic('dim_fold.png',x,0); L,R=x+600+(-201.8+37)*MM,x+600+(127.8+37)*MM
    b+=dim((L,G),(R,G),(0,75),'330',0,-14,size=Z); top=G-356.1*MM; b+=dim((x+573,top),(x+573,G),(-330,0),'356',-16,14,'end',Z); b+=title((L+R)/2,'Folded')
    # up
    x=575; o+=pic('dim_up.png',x,0); L,R=x+600+(-201.8+37)*MM,x+600+(127.8+37)*MM
    b+=dim((L,G),(R,G),(0,75),'330',0,-14,size=Z)
    b+=dim((x+665,G-575.5*MM),(x+665,G),(290,0),'576',14,14,'start',Z)
    b+=dim((x+665,G-500.5*MM),(x+665,G),(-345,0),'500 without gripper',0,0,'middle',Z).replace('<text ',f'<text transform="rotate(-90 {x+320:.1f} {G-250*MM:.1f}) translate(0 -14)" ')
    b+=title((L+R)/2,'Stretched up')
    # forward: table at pixel 600+(-117+262.2)*MM
    x=1560; y=G-(600+(262.2-117)*MM); o+=pic('dim_fwd.png',x,y); ax=x+600+(256.7-164)*MM; T=ax-365.5*MM; R=ax+180*MM
    b+=f'<line x1="{ax:.1f}" y1="{G-300*MM:.1f}" x2="{ax:.1f}" y2="{G+8:.1f}" stroke="{RED}" stroke-width="2.4" stroke-dasharray="16 5 4 5"/>'
    b+=dim((T,G),(R,G),(0,75),'546',0,-14,size=Z); b+=dim((R,G-295.5*MM),(R,G),(75,0),'296',14,14,'start',Z)
    b+=dim((T,G-295.5*MM),(ax,G-295.5*MM),(0,-50),'366 from the J1 axis',0,-14,size=Z)
    b+=f'<line x1="{ax-180*MM:.1f}" y1="{G-295.5*MM:.1f}" x2="{R+82:.1f}" y2="{G-295.5*MM:.1f}" stroke="{INK}" stroke-width="1"/>'
    b+=title((T+R)/2,'Stretched forward')
    # from above
    x=1560+80; y=-655; cx,cy=x+600,y+600; o+=pic('dim_top.png',x,y)
    b+=f'<circle cx="{cx}" cy="{cy}" r="{180*MM:.1f}" fill="none" stroke="{GRY}" stroke-width="2" stroke-dasharray="10 7"/>'
    b+=dim((cx-173*MM,cy+149.6*MM),(cx+173*MM,cy+149.6*MM),(0,110),'346',0,-14,size=Z)
    b+=dim((cx,cy-180*MM),(cx,cy+149.6*MM),(400,0),'330',14,14,'start',Z)
    b+=txt(cx-190*MM*.72,cy-190*MM*.72,'Ø360',Z,'end',GRY,600)+txt(cx,cy-180*MM-34,'Folded, from above',Z+2,'middle',INK,700)
    b=f'<line x1="-30" y1="{G}" x2="2790" y2="{G}" stroke="{GRY}" stroke-width="2.4"/>'+b
    return f'<svg viewBox="-60 -445 2890 1720" xmlns="http://www.w3.org/2000/svg">{o}{b}</svg>'
def fig_round():
    s=42; b=lead('Base cover',330,860,672,944,'end',s)+lead('Leg',1130,1290,1090,1110,'start',s,'five, one screw each')+lead('Base body',330,1240,690,1075,'end',s,'holds only J1')
    return svg('round_hero.png',(1500,1500),(-110,190,1700,1190),b)
def fig_ropen():
    s=36; b=lead('J1 hub',560,330,600,480,'end',s)+lead('J1 housing',150,640,480,590,'end',s,'lies in a saddle')+lead('Post for the cover',1010,420,785,610,'start',s,'four')
    b+=lead('Pocket for the sensor board',900,1010,735,668,'start',s,'optional ')+lead('Cable gland',420,1080,512,825,'end',s,'M16 × 1.5')
    return svg('round_open.png',(1300,1300),(-130,250,1560,1132),b)
def halo(b):   # leader lines that stay visible on dark parts
    b=re.sub(r'(<line [^>]*) stroke="[^"]*" stroke-width="1.3"/>',r'\1 stroke="#fff" stroke-width="4"/>\1 stroke="'+INK+r'" stroke-width="1.6"/>',b)
    return b.replace('r="3.6" fill="'+INK+'"/>','r="5" fill="'+INK+'" stroke="#fff" stroke-width="2"/>')
def fig_boxr():
    s=31; b=lead('Remote stop socket',150,700,350,682,'end',s,'GX12, 2 pins')+lead('Power switch',150,560,450,690,'end',s)+lead('XT60 socket',150,900,575,740,'end',s,'12 V input')
    b+=lead('Cable to the arm',820,1050,705,780,'start',s,'Weipu SP21, 7 pins')+lead('USB port',400,1050,555,858,'end',s,'of the ESP32 board')
    b+=lead('Emergency stop',900,370,705,430,'start',s)+lead('Fan grille',1160,640,1000,690,'start',s)
    b=halo(b)
    return svg('box_rear.png',(1300,1300),(-350,320,2000,790),b)
def fig_boxo():
    s=31; b=lead('Raspberry Pi 5',150,700,420,650,'end',s,'optional ')+lead('Fan',150,500,345,500,'end',s,'optional ')+lead('Button body',400,960,635,650,'end',s,'emergency stop')
    b+=lead('Socket for the arm cable',480,330,585,390,'end',s)+lead('XT60 socket',760,330,700,430,'start',s)+lead('Power switch',1010,400,815,470,'start',s)+lead('Remote stop socket',1130,500,925,500,'start',s)
    b+=lead('ESP32 servo board',1130,600,800,600,'start',s)+lead('5 V converter',1130,730,930,745,'start',s,'optional ')+lead('Relay and fuses',1130,900,790,770,'start',s)
    b=halo(b)
    return svg('box_open.png',(1300,1300),(-350,270,2000,760),b)

# --- gripper
def fig_grip():
    b=''
    for a in [(1,190,170,345,235),(2,75,330,290,443),(3,1030,330,800,560),(4,1040,740,890,625),(5,900,880,650,790),(6,75,720,340,715),(7,190,960,400,935)]: b+=big(*a,k=1.9)
    return svg('grip.png',(1100,1100),(30,95,1050,925),b)
def fig_gopen():
    b=''
    for a in [(8,170,120,500,440),(9,840,180,700,370),(10,1010,330,826,440),(4,60,760,190,610),(6,60,330,350,450),(11,1040,680,712,581),(12,960,920,745,780)]: b+=big(*a,k=1.9)
    return svg('grip_open.png',(1100,1100),(15,75,1070,925),b)
