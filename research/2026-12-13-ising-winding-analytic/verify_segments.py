"""Exact arithmetic controls for the arbitrary-segment winding coefficient.
Python standard library; no network, no private files; not a formal proof of the
high-temperature combinatorial reduction."""
from fractions import Fraction as F
from math import comb
from collections import Counter
from itertools import combinations, permutations, accumulate
def terms(L,H):
    T=2*comb(L,2)*(L-2)*(H-2)+6*comb(L,3)*(L-3)*(H-2)+comb(L,4)*(L-4)*(2*(H-1)+4*(H-2))
    U=L*(4*(H-2)+4*(L-2)*(H-2)+comb(L-2,2)*(2*(H-1)+2*(H-2)))
    V=(4*comb(L,2)+6*comb(L,3))*(H-1)
    return T,U,V
def coefficients(L,H,b):
    assert L>=4 and L%2==0 and L%b==0 and H>=max(8,2*b) and b>=2
    X=F((b-1)*((H-b+1)//b),H)
    Y=F((b-1)*((H-b)//b),H-1)
    T,U,V=terms(L,H)
    A=T*X+(U-V)*Y
    B=2*(H-1)*L*((L-2)*X+Y)
    assert A>B>0
    return A,B
def adjacency(H,L,b):
    sizes=[len(range(o,H-b+1,b)) for o in range(b)]
    N=((H-b+1)//b)*L
    d={0:1}
    for _ in range(L-1):
        e=Counter()
        for k,n in d.items():
            for v in sizes:
                e[k+v]+=n
        d=e
    out=[]
    for i in range(H-1):
        v=F(0)
        for o,M in enumerate(sizes):
            if any(k<=i<k+b-1 for k in range(o,H-b+1,b)):
                v+=sum(F(N*n,M+k) for k,n in d.items())/b**L
        out.append(v)
    assert sum(out)==F((b-1)*N,L)
    return out
def direct(L,H,b):
    X=F((b-1)*((H-b+1)//b),H)
    Y=F((b-1)*((H-b)//b),H-1)
    ax=adjacency(H-1,L,b)
    A=F(0)
    patterns={2:[(2,-2),(-2,2)],3:sorted(set(permutations((2,-1,-1)))|set(permutations((-2,1,1)))),4:sorted(set(permutations((1,1,-1,-1))))}
    for k,ps in patterns.items():
        for cols in combinations(range(L),k):
            for pat in ps:
                ds=[0]*L
                for j,t in zip(cols,pat):
                    ds[j]=t
                v=list(accumulate(ds));low=min(v);v=[x-low for x in v]
                for z in range(H-max(v)):
                    row=[x+z for x in v]
                    x={(row[j],j) for j in range(L)}
                    y={(i,j) for j in range(L) for i in range(min(row[j-1],row[j]),max(row[j-1],row[j]))}
                    A+=X*sum((i,(j+1)%L) in x for i,j in x)+Y*sum((i,(j+1)%L) in y for i,j in y)-sum(ax[i] for i,j in y if (i+1,j) in y)
    return A
def main():
    # A-B = X(P0(u)+v P1(u))/12 + Y(Q0(u)+v Q1(u)).
    P0=[2112,4920,3950,1457,262,19]
    P1=[384,840,654,237,42,3]
    Q0=[0,56,38,6]
    Q1=[8,14,7,1]
    pol=lambda c,u:sum(a*u**i for i,a in enumerate(c))
    assert all(a>=0 for a in P0+P1+Q0+Q1) and P0[0]>0
    # Both sides of each identity have degree <=5 in u, <=1 in v.
    # Agreement at six u nodes and two v nodes proves the identities.
    for u in range(6):
        for v in range(2):
            L,H=u+4,v+8
            T,U,V=terms(L,H)
            assert 12*(T-2*(H-1)*L*(L-2))==pol(P0,u)+v*pol(P1,u)
            assert U-V-2*(H-1)*L==pol(Q0,u)+v*pol(Q1,u)
    controls=[[2,4,8,"132","66"],[2,6,9,"2260","620/3"],[3,6,8,"14862/7","192"],[3,6,11,"194256/55","3408/11"],[4,4,8,"132","66"],[4,8,17,"538731/17","16272/17"],[5,10,10,"409888/9","656"],[6,6,12,"34185/11","280"],[7,14,14,"6010044/13","2040"]]
    for b,L,H,a,bval in controls:
        A,B=coefficients(L,H,b)
        assert A==F(a) and B==F(bval) and direct(L,H,b)==A
    prior=[[4,8,"132","66"],[4,16,"2442/5","207"],[4,24,"19860/23","350"],[8,16,"157233/5","954"],[8,32,"4848039/62","2289"],[8,48,"5893481/47","3630"],[12,24,"12159210/23","3810"],[12,48,"56851575/47","8547"],[12,72,"134428486/71","13294"],[16,32,"111408297/31","9786"],[16,64,"110930425/14","21285"],[16,96,"1165008627/95","32798"],[20,40,"199602504/13","20034"],[20,80,"2618653416/79","42807"],[20,120,"6065033784/119","65598"],[32,64,"304931435","87930"],[32,128,"162262377285/254","183117"],[32,192,"185825941351/191","278334"],[64,128,"2849451160749/127","744186"],[64,256,"7803261544239/170","1518237"],[64,384,"26568585796815/383","2292350"],[128,256,"130823575999263/85","6120954"],[128,512,"3181344294741789/1022","12363069"],[128,768,"3594680102138271/767","18605310"],[256,512,"7443808349535771/73","49646586"],[256,1024,"139863360272733375/682","99781245"],[256,1536,"473067630036075327/1535","149916158"],[512,1024,"2264171759907949695/341","399906810"],[512,2048,"54517754873357286525/4094","801772797"],[512,3072,"61399166893805930111/3071","1203639294"],[1024,2048,"877408144146978884349/2047","3210227706"],[1024,4096,"781190413909925119573/910","6428305917"],[1024,6144,"7913848743888705162495/6143","9646385150"],[4096,8192,"14474089058493366878284797/8191","205982318586"],[4096,16384,"38613284446199174915378175/10922","412090411005"],[4096,24576,"130337515494673795832624127/24575","618198507518"],[16384,32768,"33935589216706443379783730907/4681","13191321157626"],[16384,65536,"633528779810043255382626611199/43690","26384655359997"],[16384,98304,"2138232138323485345683528011775/98303","39577989578750"]]
    for L,H,a,bval in prior:
        assert coefficients(L,H,4)==(F(a),F(bval))
    print("PASS: polynomial identities, 9 direct path controls, 39 prior geometries")
if __name__=="__main__":
    main()
