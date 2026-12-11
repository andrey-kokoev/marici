// Fix an independent outside set of size 16. On a cover of c<=4 vertices
// search complement types of its 16 neighbors, enforcing i(G)=65536+196.
// For each match emit witnesses for the requested second values.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <vector>
using namespace std;
int c,full,base,order[16],mult[16],avoidmask[16],row[16],todo;long long fits;
bool want[65733];
void hit(int b,int i,int p){if(!want[b])return;want[b]=false;todo--;printf("65732 %d %d",b,c);for(int j=0;j<=full;j++)printf(" %d",mult[j]);printf(" %d %d\n",i,p);}
void test(){
 fits++;int idx=0;
 for(int j=0;j<=full;j++)for(int k=0;k<mult[j];k++)row[idx++]=j;
 assert(idx==16);for(int t=0;t<=full;t++){int mask=0;for(int j=0;j<16;j++)if(!(t&~row[j]))mask|=1<<j;avoidmask[t]=mask;}
 for(int i=0;i<=full && todo;i++){
  int q=avoidmask[i];
  for(int p=q;;p=(p-1)&q){int pow=1<<(16-__builtin_popcount((unsigned)p));int b=pow;
   for(int t=full^i;t;t=(t-1)&(full^i))b+=1<<__builtin_popcount((unsigned)(avoidmask[t]&~p));
   hit(b,i,p);if(!p || !todo)break;
  }
 }
}
void search(int j,int left,int free){
 if(!todo)return;
 if(j==full){if(!left){mult[0]=free;test();}return;}
 int t=order[j],z=0;for(int k=0;k<j;k++)if((order[k]&t)==t)z+=mult[order[k]];
 for(int v=0;v<=free;v++){
  int p=1<<(z+v);if(p+full-j-1>left)break;mult[t]=v;search(j+1,left-p,free-v);
 }
}
int main(int argc,char**argv){assert(argc==2);int a,b;ifstream f(argv[1]);while(f>>a>>b){assert(a==65732);want[b]=true;todo++;}
 for(c=1;c<=4 && todo;c++){full=(1<<c)-1;for(int j=0;j<full;j++)order[j]=full-j;search(0,196,16);fprintf(stderr,"c=%d; graphs visited=%lld; remaining=%d\n",c,fits,todo);}
}
