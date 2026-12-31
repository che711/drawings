# Compares the part lists of build/doc_*.html with ../README.md. Run after build.sh, every "missing" must be [].
import re,html
R=open('../README.md').read()
norm=lambda s:re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s)).replace('\u00a0',' ')).strip()
num=lambda s:tuple(re.findall(r'\d+(?:\.\d+)?',s))
def rows(l):
    h=open(f'build/doc_{l}.html').read(); return [[norm(c) for c in re.findall(r'<td>(.*?)</td>',r,re.S)] for r in re.findall(r'<tr>(.*?)</tr>',h,re.S)]
def md(t): return [[x.strip() for x in ln.strip('|').split('|')] for ln in t.splitlines() if ln.startswith('|') and not re.match(r'^\|[-| ]+\|$',ln)]
for l in('en','ru'):
    D=rows(l); pt=[(c[1].replace(' ',''),num(c[2].replace(',','.')),c[3].replace(',','.')) for c in D if len(c)==4 and re.match(r'^[Ø\d]',c[2])]
    rd=[x for x in md(R.split('## Printed parts')[1].split('The arm without the gripper is about')[0]) if x[0]!='Part']
    print(l,'printed parts README',len(rd),'missing',[x for x in rd if (x[1].replace('1 each','1+1'),num(x[2]),x[3]) not in pt])
    b=[(num(c[0].replace(',','.')),c[1]) for c in D if len(c)==2]
    key=lambda x:num(re.sub(r', 1\.4 kg|, only.*','',x))
    for a,z in(('### Gripper','### Stand'),('### Stand','### Round base'),('### Round base','### Control box'),('### Control box','### Electronics')):
        hw=[x for x in md(R.split(a+'\n',1)[1].split(z+'\n')[0]) if x[0]!='Item']
        print(l,a,len(hw),'missing',[x[:2] for x in hw if not any(n[:len(key(x[0]))]==key(x[0]) and q==x[1] for n,q in b) and not (x[1]=='about 1 m')])
A,B=rows('en'),rows('ru'); print('rows',len(A),len(B),'cells',sum(map(len,A)),sum(map(len,B)))
t=norm(open('build/doc_ru.html').read().split('<body>')[1]); print('Latin words left in RU:',sorted(set(re.findall(r'\b[A-Za-z]{4,}\b',t))))
