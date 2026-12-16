#define main original_audit_main
#include "audit.cpp"
#undef main
int main(){
 int A[10][10]={{5,6,4,3,8,9,1,2,7,10},{8,4,9,1,7,3,6,5,10,2},{9,2,5,10,3,8,7,1,6,4},{10,9,3,6,2,1,4,7,5,8},{1,10,2,7,6,5,8,4,9,3},{3,5,8,2,1,7,10,6,4,9},{6,8,7,5,4,10,2,9,3,1},{2,1,6,9,5,4,3,10,8,7},{7,3,1,4,10,6,9,8,2,5},{4,7,10,8,9,2,5,3,1,6}};
 M E{};int q=0;for(int i=0;i<10;i++){set<int>r,c;for(int j=0;j<10;j++){r.insert(A[i][j]);c.insert(A[j][i]);}if(r.size()!=10||c.size()!=10||*r.begin()!=1||*r.rbegin()!=10||*c.begin()!=1||*c.rbegin()!=10)throw runtime_error("Latin control");for(int j=0;j<10;j++){int x=0;for(int k=0;k<10;k++)x+=A[i][k]*A[j][k];E[i][j]=x-293-(i==j?92:0);if(i<j)q+=E[i][j]*(E[i][j]-1)/2;}}
 I d=det(E);I w=I(36990043200LL)/55;if(d!=95*w*w||!square(d/95)||square(d/95-1)||square(d/95+1)||!square(0)||!square(1)||square(2))throw runtime_error("positive/negative control");for(long long p:{1000000007LL,1000000009LL,1000000033LL})if(d%p!=moddet(E,p))throw runtime_error("modular positive control");cout<<"PASS known Latin witness; q="<<q<<"; square quotient, three modular checks, adjacent nonsquares and small controls.\n";
}
