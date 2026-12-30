#include <algorithm>
#include <iostream>
#include <string>
using I=__int128;
I readnum(){std::string s;if(!(std::cin>>s))throw 1;I a=0;for(char c:s)if(c!='-')a=a*10+c-'0';return s[0]=='-'?-a:a;}
int main(){
 I d=readnum(),a[10][10];
 for(auto &row:a)for(auto &v:row)v=readnum();
 int x[10]={1,2,3,4,5,6,7,8,9,10},count=0;
 do{
  I val=0;
  for(int i=0;i<10;i++){
   I row=a[i][i]*x[i];
   for(int j=0;j<i;j++)row+=2*a[i][j]*x[j];
   val+=row*x[i];
  }
  if(val==d){for(int v:x)std::cout<<v<<" ";std::cout<<"\n";}
  ++count;
 }while(std::next_permutation(x,x+10));
 return count!=3628800;
}
