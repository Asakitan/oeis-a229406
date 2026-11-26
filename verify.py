"""A full Krylov-vector certificate for the directional color restrictions."""
from itertools import product

R=[r for r in product(range(4),repeat=2) if r!=(1,1)]
adj=[[i for i,(c,d) in enumerate(R)
      if not (a==c==2 or b==d==2 or a==d==0 or b==c==3)] for a,b in R]
V=[[1]*len(R)]
for _ in range(5):
    V.append([sum(V[-1][j] for j in row) for row in adj])
q=[1,-10,-13,67,-38,2]
res=[sum(c*V[5-j][i] for j,c in enumerate(q)) for i in range(15)]
assert res==[0]*15
a=[0]+[sum(v) for v in V]
p=[sum(q[j]*a[i-j] for j in range(min(5,i)+1)) for i in range(7)]
assert p==[0,15,13,-69,38,-2,0]
if __name__=='__main__':
    print('15 state residuals vanish; numerator:',p[:-1])
    groups={}
    for i,(a,b) in enumerate(R):
        k=tuple(v[i] for v in V)
        groups.setdefault(k,[]).append(str(a)+str(b))
    for k,rows in groups.items():
        print('| '+', '.join(rows)+' | '+' | '.join(map(str,k))+' |')
