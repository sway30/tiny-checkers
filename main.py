import os,json,http.client,gc
from urllib.parse import urlsplit

N={1<<((9*r+c)//2):chr(97+c)+str(r+1) for r in range(8) for c in range(r%2,8,2)}
B=sum(N)
R=[15<<((9*r+1)//2) for r in range(8)]
C=R[7],R[0]
D=(4,5),(-4,-5),(4,5,-4,-5)
center=sum(x for x,n in N.items() if 'c'<=n[0]<='f' and '3'<=n[1]<='6')
count=int.bit_count

def bits(m):
 while m:
  x=m&-m
  yield x
  m-=x

def jumps(out,x,y,cap,v,e,ds,crown,path):
 size=len(out)
 if not y&crown:
  for d in ds:
   m=y<<d if d>0 else y>>-d
   z=m<<d if d>0 else m>>-d
   if m&v and z&e:
    jumps(out,x,z,cap|m,v^m,e|m,ds,crown,path+N[z] if path else '')
 if size==len(out): out.append((x,y,cap,path))

def search(u,v,k,s,q,left,d,a,b,p):
 global nodes
 nodes-=1
 if nodes<0: raise TimeoutError
 if q==40: return 0
 key=u,v,k,s,q,left
 depth,val,flag,hint=T.get(key,(-1,0,0,None))
 if p and depth>=d and (flag==0 or (val>=b if flag>0 else val<=a)): return val
 e=B^(u|v)
 f,h=(u&k,u) if s else (u,u&k)
 A,F,H,J=e>>4,e>>5,e<<4,e<<5
 j=f&(((v&A)>>4)|((v&F)>>5))|h&(((v&H)<<4)|((v&J)<<5))
 moves=[]
 crown=C[s]
 if j:
  for x in bits(j):
   king=x&k
   jumps(moves,x,x,0,v,e|x,D[2 if king else s],0 if king else crown,N[x] if not p else '')
 else:
  i,l,m,n=f&A,f&F,h&H,h&J
  mob=i|l|m|n
  if not mob: return -10000-left
  if not d:
   uk,vk=u&k,v&k
   um,vm=u^uk,v^vk
   total=count(u|v)
   val=100*(count(u)-count(v))+(65-total)*(count(uk)-count(vk))
   val+=val*(24-total)//70
   val+=5*(count(u&center)-count(v&center))+(26-total)//2*(count(uk&center)-count(vk&center))
   val+=7*(count(um&C[1-s])-count(vm&crown))
   val+=16*(bool(um&C[1-s])*bool(vm)-bool(vm&crown)*bool(um))
   r=7*s
   val+=25*(count(um&R[6^r])-count(vm&R[1^r]))+11*(count(um&R[5^r])-count(vm&R[2^r]))
   vf,vh=(v,vk) if s else (vk,v)
   val+=3*(count(mob)-count(vf&(A|F)|vh&(H|J)))
   val+=2*(count(u&(u<<4))+count(u&(u<<5))-count(v&(v<<4))-count(v&(v<<5)))
   val=val*min(20,40-q)//20 if left else 0
   T[key]=0,val,0,None
   return val
  for mask,delta in ((i,4),(l,5),(m,-4),(n,-5)):
   for x in bits(mask):
    y=x<<delta if delta>0 else x>>-delta
    moves.append((x,y,0,N[x]+N[y] if not p else ''))
 if not left: return 0
 killer=K.get(p)
 if len(moves)>1:
  moves.sort(key=lambda t:(t[:3]==hint,count(t[2]),bool(t[1]&crown and not t[0]&k),t[:2]==killer,history.get(t[:2],0)),reverse=True)
 best,start=-20000,a
 for idx,(x,y,c,path) in enumerate(moves):
  nk=k&~(x|c)
  if x&k or y&crown: nk|=y
  child=v^c,u^x^y,nk,1-s,0 if c else q+1,left-1
  nd=max(0,d-(len(moves)>1))
  if idx:
   red=int(idx>=3 and d>=4 and not c and not y&crown)
   z=-search(*child,nd-red,-a-1,-a,p+1)
   if red and z>a: z=-search(*child,nd,-a-1,-a,p+1)
  if not idx or a<z<b: z=-search(*child,nd,-b,-a,p+1)
  if z>best: best,pick,name=z,(x,y,c),path
  a=max(a,z)
  if a>=b:
   if not c:
    K[p]=x,y
    history[x,y]=history.get((x,y),0)+d*d
   break
 T[key]=d,best,(best>=b)-(best<=start),pick
 if not p: root[0]=name
 return best

def choose(g):
 global nodes,spent
 legal=g['legal_moves']
 if len(legal)==1: return legal[0]
 cells,s,q=g['position'].split()
 u,v,k=[sum(x for x,c in zip(N,cells) if c in group) for group in ('bB','wW','BW')]
 s=int(s=='w')
 if s: u,v=v,u
 # Reserve 1200 nodes per remaining turn.
 turns=(g['max_plies']-g['plies']+1)//2
 nodes=budget=min(75000,1200+(1450000-spent-1200*turns)//max(8,38-g['plies']//2))
 if len(T)>110000:T.clear()
 move=legal[0]
 try:
  for d in range(1,min(39,g['max_plies']-g['plies'])+1):
   val=search(u,v,k,s,int(q),g['max_plies']-g['plies'],d,-20000,20000,0)
   move=root[0]
   if abs(val)>=10000: break
 except TimeoutError: pass
 spent+=budget-max(0,nodes)
 return move

def post(path,data):
 con.request('POST',path,json.dumps(data),{'Content-Type':'application/json'})
 return json.load(con.getresponse())

if __name__=='__main__':
 gc.disable()
 con=http.client.HTTPConnection(urlsplit(os.environ['MAKEFUN_ENV_URL']).netloc)
 while (g:=post('/game',{}))['status']!='done':
  T,K,history,root,spent={},{},{},[''],0
  while g['status']=='your_move':
   g=post('/move',{'game':g['game'],'move':choose(g)})
