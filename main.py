import json,os
from urllib.request import Request,urlopen

# Pad rows for 4- or 5-bit shifts.
NAMES={1<<((9*r+c)//2):chr(97+c)+str(r+1) for r in range(8) for c in range(r%2,8,2)}
BOARD=sum(NAMES)
R=[15<<((9*r+1)//2) for r in range(8)]
CROWN=R[7],R[0]
CENTER,EDGE=0x3198c00,0x80c060301
ADVANCE=[[(R[i^flip],R[i^flip^7],w) for i,w in ((0,6),(4,4),(5,11),(6,20))] for flip in (0,7)]

def bits(mask):
 while mask:
  x=mask&-mask
  yield x
  mask^=x

def shift(x,d):
 return x<<d if d>0 else x>>-d

DIRECTIONS=(4,5),(-4,-5),(4,5,-4,-5)

def jumps(out,path,cap,enemy,empty,ds,crown):
 x=path[-1]
 n=len(out)
 if not x&crown:
  for d in ds:
   mid,to=shift(x,d),shift(x,2*d)
   if mid&enemy and to&empty:
    jumps(out,path+(to,),cap|mid,enemy^mid,empty|mid,ds,crown)
 if len(out)==n:
  out.append((path[0],x,cap,path))

def masks(us,them,k,s,e):
 up,down=(us&k,us) if s else (us,us&k)
 a,b,c,d=e>>4,e>>5,e<<4,e<<5
 j=up&(((them&a)>>4)|((them&b)>>5))|down&(((them&c)<<4)|((them&d)<<5))
 return j,up&a,up&b,down&c,down&d

def moves_of(j,a,b,c,d,k,s,e,them):
 if not j:
  return [(x,y,0,(x,y)) for mask,delta in ((a,4),(b,5),(c,-4),(d,-5))
          for x in bits(mask) for y in (shift(x,delta),)]
 out=[]
 for x in bits(j):
  king=x&k
  jumps(out,(x,),0,them,e|x,DIRECTIONS[2 if king else s],0 if king else CROWN[s])
 return out

def evaluate(u,v,k,s,m,q):
 uk,vk=u&k,v&k
 total=(u|v).bit_count()
 score=100*(2*u.bit_count()-total)+(64-total)*(uk.bit_count()-vk.bit_count())
 score+=score*(24-total)//72
 score+=9*((u&CENTER).bit_count()-(v&CENTER).bit_count())-5*((uk&EDGE).bit_count()-(vk&EDGE).bit_count())
 score+=3*m.bit_count()
 for a,b,w in ADVANCE[s]:
  score+=w*((u&~k&a).bit_count()-(v&~k&b).bit_count())
 return score*(40-q)//22 if q>18 else score

def choose(g,tt,spent):
 legal=g['legal_moves']
 if len(legal)==1: return legal[0],spent
 cells,turn,q=g['position'].split()
 s,q,left=turn=='w',int(q),g['max_plies']-g['plies']
 u,v,k=[sum(x for x,pc in zip(NAMES,cells) if pc in t) for t in ('bB','wW','BW')]
 if s: u,v=v,u
 budget=27000 if spent<830000 else 2500
 if len(tt)>90000: tt.clear()
 nodes=budget
 killers=[None]*64
 hist={}

 def negamax(u,v,k,s,q,left,d,a,b,p):
  nonlocal nodes
  nodes-=1
  if nodes<0: raise TimeoutError
  if q==40: return 0
  key=u,v,k,s,q,left
  depth,value,flag,hint=tt.get(key,(-1,0,0,None))
  if p and depth>=d:
   if abs(value)>9000: value+=-p if value>0 else p
   if not flag or (value>=b if flag>0 else value<=a): return value
  e=BOARD^(u|v)
  j,f,g,h,i=masks(u,v,k,s,e)
  mobile=f|g|h|i
  if not (j|mobile): return p-10000
  if not left: return 0
  if d<=0 and not j: return evaluate(u,v,k,s,mobile,q)
  moves=moves_of(j,f,g,h,i,k,s,e,v)
  crown,killer=CROWN[s],killers[p]
  if len(moves)>1:
   def order(m):
    x,y,c,_=m
    return 100000*(m==hint)+5000*c.bit_count()+4000*bool(y&crown and not x&k)+2000*(m==killer)+hist.get((x,y),0)
   moves.sort(key=order,reverse=True)
  best,start=-11000,a
  nd=max(0,d-1)
  for move in moves:
   x,y,c,_=move
   nk=k&~(x|c)
   if x&k or y&crown: nk|=y
   score=-negamax(v^c,u^x^y,nk,s^1,0 if c else q+1,left-1,nd,-b,-a,p+1)
   if score>best:
    best,pick,a=score,move,max(a,score)
    if a>=b:
     if not j:
      killers[p]=move
      hist[x,y]=hist.get((x,y),0)+d*d
     break
  flag=(best>=b)-(best<=start)
  value=best+(p if best>9000 else -p if best<-9000 else 0)
  tt[key]=d,value,flag,pick
  return best

 move=legal[0]
 key=u,v,k,s,q,left
 try:
  for d in range(1,min(left,28)+1):
   score=negamax(u,v,k,s,q,left,d,-11000,11000,0)
   move=''.join(map(NAMES.get,tt[key][3][3]))
   if abs(score)>9000: break
 except TimeoutError: pass
 return move,spent+budget-max(0,nodes)

def run():
 url=os.environ['MAKEFUN_ENV_URL'].rstrip('/')
 def post(path,data):
  with urlopen(Request(url+path,json.dumps(data).encode(),{'Content-Type':'application/json'})) as res:
   return json.load(res)
 while (g:=post('/game',{}))['status']!='done':
  tt,spent={},0
  while g['status']=='your_move':
   move,spent=choose(g,tt,spent)
   g=post('/move',{'game':g['game'],'move':move})

if __name__=='__main__': run()
