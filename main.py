import json,math,os,sys
L=math.log;E=math.exp
def f(x,y):
 n=len(x);a=sum(x)/n;b=sum(y)/n;d=sum((v-a)**2 for v in x)
 if not d:return 0,b,0
 s=sum((p-a)*(q-b)for p,q in zip(x,y))/d;c=b-s*a
 t=sum((q-b)**2 for q in y);r=sum((q-(c+s*p))**2 for p,q in zip(x,y))
 return s,c,1-r/t if t else 0
def g(G,p=1):
 d=G['daily_visits'];v=G['visits'];z=[i for i,x in enumerate(d)if x]
 if not z:return
 a=d[z[0]:];n=len(a);w=[min(x,max(3*sorted(a)[n//2],1))for x in a]
 x=list(range(n));y=[L(max(v,1))for v in w]
 s,b,r=f(x,y);k=[i for i in range(n)if y[i]-(b+s*x[i])<.9]
 if len(k)>2:s,b,r=f([x[i]for i in k],[y[i]for i in k])
 e=max(min(s,.1),-.03)
 q=L(max(E(b+s*(n-1))*(30 if abs(e)<1e-9 else((1+e)**30-1)/e)/max(100000-v,1),1e-6))
 q+=.2*(G['favorites']/max(v,1)-.05)*10
 q+=.1*(G['avg_session_min']-14)/10
 if n>5:q+=.4*r
 if n<5:q-=p
 return q
def m(S):
 A=S['games']
 if not A:return[]
 V=[G for G in A if G['visits']<25000]
 s=sorted(f(list(range(len(G['daily_visits']))),[L(max(x,1))for x in G['daily_visits']])[0]for G in A)
 M=s[len(s)//2];P=sum(x>.05 for x in s)/max(len(s),1)
 k=0 if M<-.009 and P<.29 else 2 if M<.005 else 5 if M<.022 else 10
 R=[]
 for G in V:
  q=g(G,0 if k==10 else 1)
  if q is not None:R.append((q,G['id']))
 R.sort(key=lambda t:(-t[0],t[1]))
 return[i for _,i in R]if len(V)<3 else[i for _,i in R[:k]]
def M():
 if len(sys.argv)>2:i,o=sys.argv[1],sys.argv[2]
 else:
  a=os.environ.get('MAKEFUN_INPUT_DIR','/input');b=os.environ.get('MAKEFUN_OUTPUT_DIR','/output');n=sorted(x for x in os.listdir(a)if x.endswith('.in'))[0];i=a+'/'+n;o=b+'/'+n[:-3]+'.out'
 d=os.path.dirname(o)
 if d:os.makedirs(d,exist_ok=True)
 json.dump({'ranked':m(json.load(open(i)))},open(o,'w'))
 open(o,'a').write('\n')
if __name__=='__main__':M()
