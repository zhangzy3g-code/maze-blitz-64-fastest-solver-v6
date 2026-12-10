import os
A=b"0"*46+b"1"+b"0"*22+b"1"+b"0"*13+b"1"+b"0"*172
B=b"\x02"*35+b"\x00"+b"\x02"*220
def strip(ob,W,sb,eb,bud):
 p=(1<<sb)|(1<<eb);cur=ob
 for _ in range(bud):
  u,d,l,r=cur>>W,cur<<W,cur>>1,cur<<1
  lv=cur&~((u&d)|(l&r)|((u^d)&(l^r)))&~p
  if not lv:break
  cur^=lv
 else:return None
 u,d,l,r=cur>>W,cur<<W,cur>>1,cur<<1
 if((u&d&l)|(u&d&r)|(u&l&r)|(d&l&r))&cur:return None
 c=cur.bit_count()
 if c<2 or(cur&(cur>>1)).bit_count()+(cur&(cur>>W)).bit_count()!=c-1:return None
 return cur,c
def deg(f,i,W,c):
 col=i%W;d=0;s=-1
 for o,ok in((-1,col>0),(1,col<c-1),(-W,i>=W),(W,i+W<len(f))):
  if ok and f[i+o]!=35:d+=1;s=i+o
 return d,s
def cell(f,si,ei,W):
 pad=b"#"*W;st=bytearray((pad+f+pad).translate(B));s,e=si+W,ei+W;st[s]=1
 cur=[s];nxt=[];lv=0
 while cur:
  lv+=1;ap=nxt.append
  for u in cur:
   for v in(u-1,u+1,u-W,u+W):
    if v==e:return lv
    if st[v]==2:st[v]=1;ap(v)
  cur,nxt=nxt,cur;nxt.clear()
 return -1
def dfs_tree(f,si,ei,W,oc):
 pad=b"#"*W;f=pad+f+pad;si+=W;ei+=W
 st=bytearray(f.translate(B));stack=[(si,-1,0)];vis=0;ans=-1
 while stack:
  u,prev,d=stack.pop()
  if st[u]==1:continue
  l=f.rfind(b"#",0,u)+1;r=f.find(b"#",u)-1
  vis+=st[l:r+1].count(2);st[l:r+1]=b"\x01"*(r-l+1)
  if l<=ei<=r:ans=d+abs(ei-u)
  for x in(l,r):
   for v in(x-W,x+W):
    if v!=prev and st[v]==2:stack.append((v,x,d+abs(x-u)+1))
 if vis==oc:return ans
 return None
def solve(rows,R,C):
 n=R*C;W=C+1;f=b"#".join(rows);si=f.find(b"S");ei=f.find(b"E")
 if si<0 or ei<0:return -1
 if si==ei:return 0
 d=si-ei
 if d in(1,-1,W,-W):return 1
 ds,ss=deg(f,si,W,C);de,se=deg(f,ei,W,C)
 if ds==0 or de==0:return -1
 if ds==1 and ss!=ei and deg(f,ss,W,C)[0]<=1:return -1
 if de==1 and se!=si and deg(f,se,W,C)[0]<=1:return -1
 sr,sc=divmod(si,W);er,ec=divmod(ei,W);manh=abs(sr-er)+abs(sc-ec)
 if de>2 and n>=2000 and(n-f.count(35)+R-1)/n>=.70:
  top=max(0,min(sr,er)-4);bot=min(R-1,max(sr,er)+4)
  lft=max(0,min(sc,ec)-4);rgt=min(C-1,max(sc,ec)+4)
  if(bot-top+1)*(rgt-lft+1)<.55*n:
   a=solve([r[lft:rgt+1]for r in rows[top:bot+1]],bot-top+1,rgt-lft+1)
   if 0<=a<=manh+9:return a
 nb=len(f);rev=si<nb//2
 ob=int((f[::-1]if rev else f).translate(A),2)
 sb,eb=(si,ei)if rev else(nb-1-si,nb-1-ei)
 oc=ob.bit_count();of=oc/n;jf=None
 if of<.60 or n<1000:
  u,d,l,r=ob>>W,ob<<W,ob>>1,ob<<1
  jf=((((u&d)&(l|r))|((l&r)&(u|d)))&ob).bit_count()/oc
 if n>=2000 and de<=2 and(of>=.90 or(jf is not None and jf>=.85)):
  sm=1<<sb;pa=ob^(1<<eb);pf=1<<eb
  for _ in range(4):
   pn=((pf>>1)|(pf<<1)|(pf>>W)|(pf<<W))&pa
   if pn&sm:break
   if not pn:return -1
   pa^=pn;pf=pn
 if jf is not None and jf<.05:
  if n>=512 and jf<.02 and(ob&(ob>>1)).bit_count()+(ob&(ob>>W)).bit_count()==oc-1:
   a=dfs_tree(f,si,ei,W,oc)
   if a is not None:return a
  if n>=512:
   s2=strip(ob,W,sb,eb,2)
   if s2:
    cur,c=s2;m=1|(1<<(W-1))|(1<<(W+1))|(1<<(2*W));ok=1
    for bit in(sb,eb):
     if bit>=W:dg=((cur>>(bit-W))&m).bit_count()
     else:
      mm=((1<<(bit-1))if bit else 0)|(1<<(bit+1))|(1<<(bit+W))
      dg=(cur&mm).bit_count()
     if dg!=1:ok=0
    if ok:return c-1
  if jf<.02 or manh*3>oc:return cell(f,si,ei,W)
 em=1<<eb;av=ob^(1<<sb);fr=1<<sb;lv=0;chk=manh
 while fr:
  lv+=1
  new=((fr>>1)|(fr<<1)|(fr>>W)|(fr<<W))&av
  if lv==chk:
   if new&em:return lv
   chk+=2
  if not new:return -1
  av^=new;fr=new
 return -1
def main():
 try:name=next(x for x in os.listdir("/input")if x.endswith(".in"))
 except(OSError,StopIteration):name=None
 if name:
  with open("/input/"+name,"rb")as fh:data=fh.read()
 else:data=os.read(0,1<<24)
 t=data.split();out=[]
 if t:
  i=1
  for _ in range(int(t[0])):
   R,C=int(t[i]),int(t[i+1]);i+=2
   out.append(str(solve(t[i:i+R],R,C)));i+=R
 res=("\n".join(out)+"\n").encode()if out else b""
 if name:
  os.makedirs("/output",exist_ok=True)
  with open("/output/"+name[:-3]+".out","wb")as fh:fh.write(res)
 else:os.write(1,res)
if __name__=="__main__":main()
