import json as j,os,sys,urllib.request as u
V=os.environ["MAKEFUN_ENV_URL"]
R=tuple(i>>2 for i in range(32));F=tuple((i&3)*2+((i>>2)&1)for i in range(32))
I=[-1]*64
for i in range(32):I[R[i]*8+F[i]]=i
I=tuple(I);L=tuple(I[(7-R[i])*8+7-F[i]]for i in range(32))
A=(0,0,2,4,7,11,16,0);P=[];K=[]
for i in range(32):
 r,f=R[i],F[i];m=A[r]
 if 2<=r<=5 and 2<=f<=5:m+=3
 if f%7==0:m-=1
 if r==0:m+=(0,0,8,0,4,0,8,0)[f]
 P.append(m);K.append(3*(min(f,7-f)+min(r,7-r))-6)
P=tuple(P);Q=tuple(P[x]for x in L);K=tuple(K);W=tuple(K[x]for x in L)
J=[];S=[]
for i in range(32):
 r,f=R[i],F[i];a=[];b=[]
 for d,(x,y) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  p,q=r+x,f+y;z,t=r+2*x,f+2*y
  if 0<=p<8 and 0<=q<8:b.append((d,I[p*8+q]))
  if 0<=z<8 and 0<=t<8:a.append((d,I[p*8+q],I[z*8+t]))
 J.append(tuple(a));S.append(tuple(b))
J=tuple(J);S=tuple(S)
def n(s):return I[(ord(s[1])-49)*8+ord(s[0])-97]
def p(o):
 b=[0,0,0,0]
 for i,ch in enumerate(o[:32]):
  if ch!='.':b["bBwW".index(ch)]|=1<<i
 return tuple(b),0 if o[33]=="b" else 1
def z(b,k,m):
 a,c,cr=m;q=list(b);X,Y=a[0],a[-1];G2=1<<X;T2=1<<Y;i=2*k;j=2-2*k
 if q[i]&G2:
  q[i]&=~G2;q[i+1 if cr else i]|=T2
 else:q[i+1]&=~G2;q[i+1]|=T2
 q[j]&=~c;q[j+1]&=~c
 return tuple(q)
def C(b,k,q,g,t,x,o):
 w,e,r,z2=b;f=(r|z2)if k==0 else(w|e);Y=~(w|e|r|z2)&0xFFFFFFFF
 d=(0,1,2,3)if g else(2*k,2*k+1);v=0
 for a,m,l in J[q]:
  if a not in d:continue
  if(f>>m)&1 and(Y>>l)&1:
   v=1;cr=not g and R[l]==7-7*k
   nb=z(b,k,((q,l),1<<m,cr))
   if cr:o.append((t+(l,),x|(1<<m),1))
   else:C(nb,k,l,g,t+(l,),x|(1<<m),o)
 if not v and len(t)>1:o.append((t,x,0))
def g(b,k):
 o=[];t=b[2*k]|b[2*k+1]
 while t:
  z2=t&-t;i=z2.bit_length()-1;t^=z2;C(b,k,i,b[2*k+1]>>i&1,(i,),0,o)
 if o:return o
 Y=~(b[0]|b[1]|b[2]|b[3])&0xFFFFFFFF;m=b[2*k];n2=b[2*k+1];z2=7-7*k
 for O,g2 in((m,0),(n2,1)):
  t=O
  while t:
   x=t&-t;i=x.bit_length()-1;t^=x
   for a,l in S[i]:
    if not g2 and a not in(2*k,2*k+1):continue
    if(Y>>l)&1:o.append(((i,l),0,not g2 and R[l]==z2))
 return o
def f(b,t):
 s=0
 while b:
  z2=b&-b;s+=t[z2.bit_length()-1];b^=z2
 return s
def v(b):
 B=[x.bit_count()for x in b];m=(B[0]-B[2])*100+(B[1]-B[3])*130
 return m+f(b[0],P)-f(b[2],Q)+f(b[1],K)-f(b[3],W)+m*(24-sum(B))//96
T={};K3=[None]*128;H3=[0]*1024;N=[0]
class B2(Exception):pass
def o(m,t,l):
 def Z(x):
  a,c,z2=x;s=0
  if t>=0 and a[0]*32+a[-1]==t:s+=1000000
  elif c:s+=100000+c.bit_count()*1000+z2
  elif z2:s+=50000
  elif K3[l]==a[0]*32+a[-1]:s+=30000
  else:s+=H3[a[0]*32+a[-1]]
  return-s
 m.sort(key=Z)
def S2(b,k,d,a,A2,l):
 N[0]+=1
 if N[0]>6000:raise B2
 a0=a;E2=T.get((b,k));t=-1
 if E2 and E2[0]>=d:
  _,F2,V2,X=E2;t=X
  if F2==0:return V2
  if F2==1:a=max(a,V2)
  else:A2=min(A2,V2)
  if a>=A2:return V2
 if d<=0:return v(b)if k==0 else-v(b)
 m=g(b,k)
 if not m:return-100000+l
 o(m,t,l);X2=-10**9;Y2=None
 for x in m:
  V2=-S2(z(b,k,x),1-k,d-1,-A2,-a,l+1)
  if V2>X2:X2=V2;Y2=x
  if V2>a:a=V2
  if a>=A2:
   if not x[1] and not x[2]:
    K3[l]=x[0][0]*32+x[0][-1];H3[x[0][0]*32+x[0][-1]]+=d*d
   break
 F2=(X2<=a0)*2+(X2>=A2)
 T[(b,k)]=(d,F2,X2,Y2[0][0]*32+Y2[0][-1]if Y2 else -1)
 return X2
def R2(b,k,L3):
 if len(L3)==1:return L3[0]
 C2=[]
 for m in L3:
  q=[n(m[i:i+2])for i in range(0,len(m),2)];c=0
  for v,w2 in zip(q,q[1:]):
   if abs(R[w2]-R[v])==2:c|=1<<I[(R[v]+R[w2])//2*8+(F[v]+F[w2])//2]
  cr=R[q[-1]]==7-7*k
  C2.append((m,z(b,k,(q,c,cr))))
 X=L3[0];N[0]=0;O2=list(range(len(C2)))
 try:
  for d in range(1,17):
   a=-10**9;G2=[]
   for i in O2:
    m,nb=C2[i];V2=-S2(nb,1-k,d-1,-10**9,-a,1);G2.append((V2,i))
    if V2>a:a=V2
   G2.sort(reverse=True);X=C2[G2[0][1]][0];O2=[i for _,i in G2]
   if abs(G2[0][0])>99000:break
 except B2:pass
 return X
def P2(a2,D2):
 try:return j.load(u.urlopen(u.Request(V+a2,data=j.dumps(D2).encode())))
 except Exception:return{"_e":1}
def main():
 while 1:
  G2=P2("/game",{})
  if G2.get("status")=="done":break
  while G2.get("status")=="your_move":
   b,k=p(G2["position"]);L3=G2["legal_moves"];m=R2(b,k,L3)
   G2=P2("/move",{"game":G2["game"],"move":m})
   if "_e" in G2:G2=P2("/move",{"game":G2["game"],"move":L3[0]})
main()
