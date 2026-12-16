#include <array>
#include <algorithm>
#include <iostream>
#include <vector>
#include <map>
#include <set>
#include <stdexcept>
using namespace std; using I=__int128_t;
using M=array<array<int,10>,10>;
I det(const M& a){I b[10][10];for(int i=0;i<10;i++)for(int j=0;j<10;j++)b[i][j]=a[i][j]+(i==j?92:0);I prev=1;for(int k=0;k<9;k++){I p=b[k][k];if(p<=0)throw runtime_error("nonpositive pivot");for(int i=k+1;i<10;i++)for(int j=k+1;j<10;j++){I z=p*b[i][j]-b[i][k]*b[k][j];if(z%prev)throw runtime_error("non-exact division");b[i][j]=z/prev;}prev=p;}return b[9][9];}
long long moddet(const M&a,long long p){long long b[10][10];for(int i=0;i<10;i++)for(int j=0;j<10;j++)b[i][j]=(a[i][j]+(i==j?92:0)+p)%p;auto power=[p](long long x,long long e){long long y=1;while(e){if(e&1)y=y*x%p;x=x*x%p;e>>=1;}return y;};long long r=1;for(int i=0;i<10;i++){int j=i;while(j<10&&!b[j][i])++j;if(j==10)return 0;if(j!=i){for(int k=i;k<10;k++)swap(b[j][k],b[i][k]);r=(p-r)%p;}long long pivot=b[i][i],inv=power(pivot,p-2);r=r*pivot%p;for(int j=i+1;j<10;j++){long long f=b[j][i]*inv%p;for(int k=i+1;k<10;k++)b[j][k]=(b[j][k]-f*b[i][k]%p+p)%p;}}return r;}
bool square(I a){if(a<0)return false;I l=0,r=I(1)<<64;while(r-l>1){I m=(l+r)/2;if(m<=a/m)l=m;else r=m;}return l*l==a;}
struct Run {M a{};array<int,10>d{};long long count=0,squares=0,nodes=0;set<I> hist;int q;vector<array<int,3>> special;
 void finish(){++count;int cost=0;for(int i=0;i<10;i++){int s=0;for(int j=0;j<10;j++){s+=a[i][j];if(j>i)cost+=a[i][j]*(a[i][j]-1)/2;}if(s!=3)throw runtime_error("row sum");}if(cost!=q)throw runtime_error("cost");I v=det(a);for(long long p:{1000000007LL,1000000009LL,1000000033LL})if(v%p!=moddet(a,p))throw runtime_error("modular mismatch");if(v%95)throw runtime_error("quotient");hist.insert(v);if(square(v/95))++squares;}
 void rec(int i){++nodes;while(i<10&&d[i]==0)i++;if(i==10){finish();return;}if(d[i]<0)return;vector<int> c;for(int j=i+1;j<10;j++)if(d[j]>0&&a[i][j]==0)c.push_back(j);if(d[i]>(int)c.size())return;choose(i,c,0,d[i]);}
 void choose(int i,const vector<int>&c,int pos,int left){if(left==0){int old=d[i];d[i]=0;for(int j=i+1;j<10;j++){int possible=0;for(int k=i+1;k<10;k++)if(k!=j&&d[k]>0&&a[j][k]==0)possible++;if(d[j]>possible){d[i]=old;return;}}rec(i+1);d[i]=old;return;}if((int)c.size()-pos<left)return;for(int p=pos;p<=(int)c.size()-left;p++){int j=c[p];a[i][j]=a[j][i]=1;--d[j];choose(i,c,p+1,left-1);++d[j];a[i][j]=a[j][i]=0;}}
 // Relabel vertices not incident to special edges to fix vertex 0's ordinary neighbors.
 void run(){d.fill(3);set<int> touched{0};for(auto e:special){int i=e[0],j=e[1],w=e[2];a[i][j]=a[j][i]=w;d[i]-=w;d[j]-=w;touched.insert(i);touched.insert(j);}vector<int> fixed,free;for(int j=1;j<10;j++)if(a[0][j]==0)(touched.count(j)?fixed:free).push_back(j);int target=d[0];for(int mask=0;mask<(1<<(int)fixed.size());mask++){int t=target-__builtin_popcount((unsigned)mask);if(t<0||t>(int)free.size())continue;vector<int> selected;for(int k=0;k<(int)fixed.size();k++)if(mask>>k&1)selected.push_back(fixed[k]);for(int k=0;k<t;k++)selected.push_back(free[k]);for(int j:selected){a[0][j]=a[j][0]=1;--d[j];}d[0]=0;bool ok=true;for(int j=1;j<10;j++)if(d[j]<0)ok=false;if(ok)rec(1);d[0]=target;for(int j:selected){a[0][j]=a[j][0]=0;++d[j];}}cout<<"q="<<q<<" special=";for(auto e:special)cout<<"("<<e[0]<<","<<e[1]<<","<<e[2]<<")";cout<<" representatives="<<count<<" distinct_det="<<hist.size()<<" square_quotients="<<squares<<" nodes="<<nodes<<endl;}
};
int main(int argc,char**argv){int maxq=argc>1?stoi(argv[1]):2;for(int q=0;q<=maxq;q++){if(q==0){Run r;r.q=q;r.run();}if(q==1){for(int w:{-1,2}){Run r;r.q=q;r.special={{0,1,w}};r.run();}}if(q==2){for(int shared:{0,1})for(int w:{-1,2})for(int z:{-1,2}){if(w>z)continue;Run r;r.q=q;r.special={{0,1,w},{shared?0:2,shared?2:3,z}};r.run();}}}return 0;}
