_B='status'
_A=None
import json,os,urllib.request
U=os.environ['MAKEFUN_ENV_URL']
TB=bytes.maketrans(b'.bBwW',bytes(range(5)))
SQ=[chr(97+A%4*2+A//4%2)+str(A//4+1)for A in range(32)]
def nx(s,dr,df):A,B=s//4+dr,s%4*2+s//4%2+df;return A*4+(B-(A&1))//2 if 0<=A<8 and 0<=B<8 else-1
DR=(),((1,-1),(1,1)),((-1,-1),(-1,1),(1,-1),(1,1)),((-1,-1),(-1,1)),((-1,-1),(-1,1),(1,-1),(1,1))
VL=0,100,150,100,150
AD=0,0,2,4,7,11,16,0
PM,PK=[],[]
for i in range(32):
	r,f=i//4,i%4*2+i//4%2;m=AD[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(1 if f%7==0 else 0)
	if r==0:m+=(0,8,4,8)[f//2]
	PM.append(m);PK.append(3*(min(f,7-f)+min(r,7-r))-6)
EL=[[0]*32 for A in range(5)]
for i in range(32):EL[1][i]=100+PM[i];EL[2][i]=150+PK[i];EL[3][i]=-100-PM[31-i];EL[4][i]=-150-PK[i]
TT={}
ND=EV=CT=MT=SP=PL=BUD=CAP=0
ROOT=_A
def jump(b,s,sd,pa,out,cv):
	C=out;D=b[s]
	for(F,G)in DR[D]:
		B=nx(s,F,G);A=nx(B,F,G)if B>=0 else-1
		if A>=0 and not b[A]and b[B]and(b[B]<3)!=(sd==0):
			E=b[B];b[B]=0;b[A]=D;b[s]=0;H=tuple(pa)+(A,)
			if D==1 and A>=28 or D==3 and A<4:C.append((H,cv+VL[E]))
			else:
				I=len(C);jump(b,A,sd,pa+[A],C,cv+VL[E])
				if len(C)==I:C.append((H,cv+VL[E]))
			b[s]=D;b[A]=0;b[B]=E
def moves(b,sd):
	D,C=[],1 if sd==0 else 3
	for A in range(32):
		B=b[A]
		if B and C<=B<=C+1:jump(b,A,sd,[A],D,0)
	if D:return D
	F=[]
	for A in range(32):
		B=b[A]
		if B and C<=B<=C+1:
			for(G,H)in DR[B]:
				E=nx(A,G,H)
				if E>=0 and not b[E]:F.append(((A,E),0))
	return F
def make(b,mv):
	B=mv;global EV,CT,MT;A,G=b[B[0]],[]
	for(E,F)in zip(B,B[1:]):
		for(H,I)in DR[A]:
			C=nx(E,H,I)
			if C>=0 and nx(C,H,I)==F:D=b[C];G.append((C,D));EV-=EL[D][C];CT-=1;MT+=VL[D]if D>2 else-VL[D];b[C]=0;break
		EV-=EL[A][E];b[E]=0;b[F]=A;EV+=EL[A][F]
	J=0
	if A==1 and B[-1]>=28 or A==3 and B[-1]<4:J=A;EV+=EL[A+1][B[-1]]-EL[A][B[-1]];MT+=50 if A==1 else-50;b[B[-1]]=A+1
	return G,J
def unmake(b,mv,un):
	A=mv;global EV,CT,MT;H,D=un;B=b[A[-1]]
	if D:EV+=EL[D][A[-1]]-EL[B][A[-1]];MT+=-50 if D==1 else 50;B=D
	for(E,F)in zip(reversed(A[1:]),reversed(A[:-1])):EV-=EL[B][E];b[E]=0;b[F]=B;EV+=EL[B][F]
	for(G,C)in H:b[G]=C;EV+=EL[C][G];CT+=1;MT+=-VL[C]if C>2 else VL[C]
def search(b,sd,dp,al,be,ply,ncp):
	I=ply;H=al;F=sd;E=dp;B=be;global ND,ROOT;ND+=1
	if ND>CAP:raise EOFError
	if ncp>=40:return 0
	M=_A
	if E>=2:
		P=bytes(b),F;J=TT.get(P)
		if J:
			if J[0]>=E:
				K,Q=J[1],J[2]
				if Q==0:return K
				if Q==1:H=max(H,K)
				else:B=min(B,K)
				if H>=B:return K
			M=J[3]
	C=moves(b,F)
	if not C:return-100000+I
	R=C[0][1]>0
	if E<=0 and not R:A=EV+MT*(24-CT)//96;return-A if F else A
	if R:C.sort(key=lambda mc:-mc[1])
	elif M is not _A:
		for(V,W)in enumerate(C):
			if W[0]==M:C.insert(0,C.pop(V));break
	G,S,D,T=-10**9,C[0][0],H,True
	for(L,X)in C:
		Y=make(b,L);U=X>0;N=E-1 if not U else E;O=0 if U else ncp+1
		if T:A=-search(b,1-F,N,-B,-D,I+1,O);T=False
		else:
			A=-search(b,1-F,N,-D-1,-D,I+1,O)
			if D<A<B:A=-search(b,1-F,N,-B,-D,I+1,O)
		unmake(b,L,Y)
		if A>G:
			G,S=A,L
			if I==0:ROOT=L
		if A>D:
			D=A
			if D>=B:break
	if E>=2:TT[P]=E,G,0 if H<G<B else 1 if G>=B else 2,S
	return G
def choose(pos,plies):
	global ND,EV,CT,MT,SP,PL,BUD,CAP,ROOT;B=pos.split();A=bytearray(B[0].encode().translate(TB));E=0 if B[1]=='b'else 1;H=int(B[2]);EV=sum(EL[B][A]for(A,B)in enumerate(A));MT=sum(VL[A]if A<3 else-VL[A]for A in A if A);CT=sum(1 for A in A if A);BUD=max(1200,(9500000-SP)//max(50,1400-PL));CAP=BUD+3500;C=moves(A,E);F=lambda mv:''.join(SQ[A]for A in mv)
	if len(C)==1:PL+=1;return F(C[0][0])
	ND=0;G=max(C,key=lambda mc:mc[1])[0];D=2
	while D<=40:
		ROOT=_A
		try:search(A,E,D,-10**9,10**9,0,H)
		except EOFError:break
		if ROOT is not _A:G=ROOT
		if ND>BUD:break
		D+=1
	SP+=ND;PL+=1;return F(G)
def post(p,body):
	A=urllib.request.Request(U+p,data=json.dumps(body).encode())
	with urllib.request.urlopen(A)as B:return json.load(B)
while True:
	g=post('/game',{})
	if g[_B]=='done':break
	while g[_B]=='your_move':
		lm=g['legal_moves']
		try:
			mv=choose(g['position'],g['plies'])
			if mv not in lm:mv=lm[0]
		except Exception:mv=lm[0]
		g=post('/move',{'game':g['game'],'move':mv})