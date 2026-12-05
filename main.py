import json,math,os,sys
L=math.log
def r(X,Y):
 n=len(X);a=sum(X)/n;b=sum(Y)/n;d=sum((v-a)**2 for v in X)
 if not d:return 0,b,0
 m=sum((p-a)*(q-b)for p,q in zip(X,Y))/d;c=b-m*a
 t=sum((q-b)**2 for q in Y);e=sum((q-(c+m*p))**2 for p,q in zip(X,Y))
 return m,c,1-e/t if t else 0
def u(D,w=1):
 d=D['daily_visits'];v=D['visits'];z=[i for i,j in enumerate(d)if j]
 if not z:return
 a=d[z[0]:];n=len(a)
 C=max(3*sorted(a)[n//2],1);y=[L(max(min(j,C),1))for j in a]
 m,c,t=r(range(n),y);k=[i for i in range(n)if y[i]-(c+m*i)<.9]
 if len(k)>2:m,c,t=r([i for i in k],[y[i]for i in k])
 e=max(min(m,.1),-.03)
 F=c+m*(n-1)
 H=30 if abs(e)<1e-9 else((1+e)**30-1)/e
 q=L(max(math.exp(F)*H/max(100000-v,1),1e-6))
 q+=.2*(D['favorites']/max(v,1)-.05)*10
 q+=.1*(D['avg_session_min']-14)/10
 q+=.4*t if n>5 else-w if n<5 else 0
 return q
def p(S):
 A=S['games']
 if not A:return[]
 V=[D for D in A if D['visits']<25000]
 a=sorted(r(range(len(d:=D['daily_visits'])),[L(max(x,1))for x in d])[0]for D in A)
 N=len(a);M=a[N//2];P=sum(x>.05 for x in a)/N
 k=0 if M<-.009 and P<.29 else 2 if M<.005 else 5 if M<.022 else 10
 R=[(q,D['id'])for D in V if(q:=u(D,1-(k>9)))is not None]
 R.sort(key=lambda t:(-t[0],t[1]))
 return[i for _,i in R[:k if len(V)>2 else len(R)]]
def m():
 if len(sys.argv)>2:i,o=sys.argv[1:3]
 else:
  a=os.getenv('MAKEFUN_INPUT_DIR','/input');b=os.getenv('MAKEFUN_OUTPUT_DIR','/output');n=min(x for x in os.listdir(a)if x[-3:]=='.in');i=a+'/'+n;o=b+'/'+n[:-3]+'.out'
 d=os.path.dirname(o)
 if d:os.makedirs(d,exist_ok=True)
 open(o,'w').write(json.dumps({'ranked':p(json.load(open(i)))})+'\n')
if __name__=='__main__':m()
