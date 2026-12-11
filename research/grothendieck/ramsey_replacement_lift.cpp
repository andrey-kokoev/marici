// Witness search: append t independent twins on an independent neighborhood S,
// or append x on S and a leaf on x. Print the actual extension and deletion.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
constexpr int CAP=131073;static vector<uint8_t> want[CAP];int need[CAP];
int main(int argc,char**argv){assert(argc==2 || argc==3);int target=argc==3?stoi(argv[2]):15;assert(15<=target&&target<=21);ifstream in(argv[1]);int a,b,missing=0;while(in>>a>>b){assert(0<b&&b<=a&&a<CAP);if(want[a].empty())want[a].resize(a+1);if(!want[a][b]){need[a]++;missing++;want[a][b]=true;}}ios::sync_with_stdio(false);cin.tie(nullptr);string g;
 int adj[13],ind[8192],rk[8192];while(getline(cin,g)){if(!missing)continue;int n=g[0]-63;assert(n<=13&&n>=0);int full=(1<<n)-1,j=0;fill(adj,adj+n,0);for(int v=1;v<n;v++)for(int u=0;u<v;u++,j++)if((g[1+j/6]-63)>>(5-j%6)&1){adj[u]|=1<<v;adj[v]|=1<<u;}
 int len=1;ind[0]=0;for(int v=0;v<n;v++){int end=len;for(int i=0;i<end;i++)if(!(ind[i]&adj[v]))ind[len++]=ind[i]|1<<v;}
 rk[0]=1;for(int i=1;i<=full;i++){int r=i&(i-1);rk[i]=rk[r]+rk[r&~adj[__builtin_ctz(i)]];}
 assert(len==rk[full]);for(int si=0;si<len;si++){int s=ind[si],v=rk[full^s];
 for(int t=1;t<=target-n+1;t++){bool leaf=t==target+1-n;if(leaf&&n+2>target)continue;
 int a=leaf?2*len+v:len+((1<<t)-1)*v;if(a>=CAP || !need[a])continue;
 auto hit=[&](int b,int q){if(want[a][b]){want[a][b]=false;need[a]--;missing--;cout<<a<<' '<<b<<' '<<g<<' '<<s<<' '<<(leaf?-1:t)<<' '<<q<<'\n';}};
 for(int i=0;i<len && need[a];i++){int q=ind[i],d=rk[full^q],e=rk[full^(q|s)];if(leaf){hit(2*d+e,q);hit(d+e,q|2<<n);if(!(q&s))hit(2*d,q|1<<n);}
 else {hit(d+((1<<t)-1)*e,q);if(!(s&q))for(int l=1;l<=t;l++)hit(d+((1<<(t-l))-1)*e,q|(((1<<l)-1)<<n));}}
 }} }
}
