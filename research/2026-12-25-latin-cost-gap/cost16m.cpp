// Third implementation of the cost<=16 census of balanced integer perturbations (alternating closed walks).
#include <bits/stdc++.h>
using namespace std;
typedef __int128 i128;
static int E[20][20]; static int COST=16; static long long leaves=0;
static unordered_set<uint64_t> seen; static set<tuple<int,int,vector<long long>>> prof;
static vector<int> len;
static inline uint64_t mix(uint64_t x){x+=0x9e3779b97f4a7c15ULL;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;x=(x^(x>>27))*0x94d049bb133111ebULL;return x^(x>>31);}
static uint64_t H=0;
static inline uint64_t h(int i,int j,int w){return w?mix(((uint64_t)i<<32)|((uint64_t)j<<16)|(uint16_t)(w+100)):0;}
static set<tuple<int,int,vector<long long>>> targ; static set<pair<int,vector<int>>> mats;
static void keep(int n,int s){ vector<int> p(n),best; iota(p.begin(),p.end(),0); vector<int> m(n*n);
  do{ for(int i=0;i<n;i++)for(int j=0;j<n;j++)m[i*n+j]=E[p[i]][p[j]]; if(best.empty()||m<best)best=m; }while(next_permutation(p.begin(),p.end())); mats.insert({n*100+s,best}); }
static void emit(int n,int s){
  leaves++; if(!seen.insert(H^mix(n)).second) return;
  static i128 P[20][20],Q[20][20]; i128 tr[20],c[20];
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)P[i][j]=(i==j);
  for(int k=1;k<=n;k++){ for(int i=0;i<n;i++){ for(int j=0;j<n;j++)Q[i][j]=0;
        for(int l=0;l<n;l++){ i128 x=P[i][l]; if(!x)continue; for(int j=0;j<n;j++) if(E[l][j]) Q[i][j]+=x*E[l][j]; } }
    i128 t=0; for(int i=0;i<n;i++){t+=Q[i][i]; for(int j=0;j<n;j++)P[i][j]=Q[i][j];} tr[k]=t; }
  c[0]=1; for(int k=1;k<=n;k++){ i128 t=0; for(int j=1;j<=k;j++) t+=((j&1)?1:-1)*c[k-j]*tr[j]; if(t%k){fprintf(stderr,"newton\n");exit(1);} c[k]=t/k; }
  // c[k]=e_k; char poly coefficients are (-1)^k e_k
  int d=n; while(d>0&&c[d]==0)d--; vector<long long> v(d+1); for(int k=0;k<=d;k++)v[k]=(long long)((k&1)?-c[k]:c[k]);
  if(v.size()<3||v[2]!=-s){fprintf(stderr,"cost\n");exit(1);}
  prof.insert({s,n,v});
  if(targ.count({s,n,v})) keep(n,s);
}
static void walk(int i,int k,int u,int first,int v,int s);
static void start(int i,int v,int s){ if(i==(int)len.size()){emit(v,s);return;} for(int u=0;u<=v;u++) walk(i,0,u,u,max(v,u+1),s); }
static void walk(int i,int k,int u,int first,int v,int s){
  int L=len[i], sign=(k&1)?-1:1;
  for(int w=0;w<=v;w++){
    if(w==u||(k==L-1&&w!=first))continue; int a=E[u][w]; if(a*sign<0)continue; int b=a+sign, cost=s+b*b-a*a; if(cost>COST)continue;
    int x=min(u,w),y=max(u,w); H^=h(x,y,a)^h(x,y,b); E[u][w]=E[w][u]=b;
    if(k+1==L) start(i+1,v,cost); else walk(i,k+1,w,first,max(v,w+1),cost);
    E[u][w]=E[w][u]=a; H^=h(x,y,a)^h(x,y,b);
  }
}
static void part(int rem,int m){ if(!rem){ seen.clear(); start(0,0,0); return;} for(int k=m;k<=rem;k+=2){len.push_back(k); part(rem-k,k); len.pop_back();} }
int main(int argc,char**argv){ if(argc>1)COST=atoi(argv[1]);
  { ifstream f("p16.txt"); string line; int k=0; while(getline(f,line)){ if(k==48||k==58||k==2970){ istringstream q(line); int a,b; q>>a>>b; vector<long long>c; long long x; while(q>>x)c.push_back(x); targ.insert({a,b,c}); } k++; } } for(int u=4;u<=COST;u+=2){ part(u,4); fprintf(stderr,"units %d leaves %lld profiles %zu\n",u,leaves,prof.size()); }
  for(auto&t:mats){ int i=0; printf("M %d %d",t.first%100,t.first/100); for(int x:t.second)printf(" %d",i++<0?x:-x); printf("\n"); } }
