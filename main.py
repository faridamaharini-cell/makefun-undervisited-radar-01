import json,math,os,sys
L=math.log;E=math.exp
def r(x,y):
 n=len(x);a=sum(x)/n;b=sum(y)/n;d=sum((v-a)**2 for v in x)
 if not d:return 0,b,0
 s=sum((p-a)*(q-b)for p,q in zip(x,y))/d;c=b-s*a
 t=sum((q-b)**2 for q in y);u=sum((q-(c+s*p))**2 for p,q in zip(x,y))
 return s,c,1-u/t if t else 0
def c(G,p=1):
 d=G['daily_visits'];v=G['visits'];z=[i for i,j in enumerate(d)if j]
 if not z:return
 a=d[z[0]:];n=len(a)
 C=max(3*sorted(a)[n//2],1);x=range(n);y=[L(max(min(j,C),1))for j in a]
 s,b,t=r(x,y);k=[i for i in range(n)if y[i]-(b+s*x[i])<.9]
 if len(k)>2:s,b,t=r([x[i]for i in k],[y[i]for i in k])
 e=max(min(s,.1),-.03)
 q=L(max(E(b+s*(n-1))*(30 if abs(e)<1e-9 else((1+e)**30-1)/e)/max(100000-v,1),1e-6))
 q+=.2*(G['favorites']/max(v,1)-.05)*10
 q+=.1*(G['avg_session_min']-14)/10
 if n>5:q+=.4*t
 if n<5:q-=p
 return q
def p(S):
 A=S['games']
 if not A:return[]
 V=[G for G in A if G['visits']<25000]
 s=sorted(r(range(len(d:=G['daily_visits'])),[L(max(x,1))for x in d])[0]for G in A)
 M=s[len(s)//2];P=sum(x>.05 for x in s)/max(len(s),1)
 k=0 if M<-.009 and P<.29 else 2 if M<.005 else 5 if M<.022 else 10
 R=[(q,G['id'])for G in V if(q:=c(G,0 if k==10 else 1))is not None]
 R.sort(key=lambda t:(-t[0],t[1]))
 return[i for _,i in R[:len(R)if len(V)<3 else k]]
def M():
 if len(sys.argv)>2:i,o=sys.argv[1:3]
 else:
  a=os.getenv('MAKEFUN_INPUT_DIR','/input');b=os.getenv('MAKEFUN_OUTPUT_DIR','/output');n=min(x for x in os.listdir(a)if x[-3:]=='.in');i=a+'/'+n;o=b+'/'+n[:-3]+'.out'
 d=os.path.dirname(o)
 if d:os.makedirs(d,exist_ok=True)
 open(o,'w').write(json.dumps({'ranked':p(json.load(open(i)))})+'\n')
if __name__=='__main__':M()
