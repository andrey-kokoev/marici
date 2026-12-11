// Audit a whole witness stream by direct independent-set enumeration.
// Input: TARGETS WITNESSES... . Fail on a repeated, missing or incorrect pair.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <cstdlib>
#include <vector>
using namespace std;
static std::vector<uint8_t> need[131073];static int ind[1<<21];
int main(int argc,char**argv){assert(argc>=3);int target=getenv("WITNESS_ORDER")?atoi(getenv("WITNESS_ORDER")):17;assert(17<=target && target<=21);int a,b,num=0;ifstream targets(argv[1]);assert(targets);
 while(targets>>a>>b){assert(0<b&&b<=a&&a<131073);if(need[a].empty())need[a].resize(a+1);assert(!need[a][b]);need[a][b]=1;num++;}assert(targets.eof());
 array<int,22> counts{};string prev;int ps=-1,pt=0,adj[21]{},n=0,len=0;
 for(int i=2;i<argc;i++){ifstream f(argv[i]);assert(f);int s,t,q;string g;
 while(f>>a>>b>>g>>s>>t>>q){if(g!=prev||s!=ps||t!=pt){prev=g;ps=s;pt=t;
 int h=g.at(0)-63;assert(h>=0 && h<=13 && s>=0 && s<(1<<h));n=h+(t==-1?2:t);assert((t==-1||t>=1)&&n<=target);
 assert(g.size()==1u+(h*(h-1)/2+5)/6);fill(adj,adj+n,0);int k=0;
 for(int v=0;v<h;v++)for(int u=0;u<v;u++,k++)if((g[1+k/6]-63)>>(5-k%6)&1){adj[u]|=1<<v;adj[v]|=1<<u;}
 for(int v=h;v<(t==-1?h+1:n);v++)for(int u=0;u<h;u++)if(s>>u&1){adj[u]|=1<<v;adj[v]|=1<<u;}
 if(t==-1){adj[h]|=1<<(h+1);adj[h+1]|=1<<h;}
 bool easy=n<target;for(int v=0;v<n;v++){if(__builtin_popcount((unsigned)adj[v])<=2 || find(adj,adj+v,adj[v])!=adj+v)easy=true;
 for(int u=0;u<v;u++)assert(!(adj[v]>>u&1)||!(adj[u]&adj[v]));}assert(easy);
 len=1;ind[0]=0;for(int v=0;v<n;v++){int end=len;for(int j=0;j<end;j++)if(!(ind[j]&adj[v]))ind[len++]=ind[j]|(1<<v);}}
 assert(0<=q&&q<(1<<n));for(int v=0;v<n;v++)if(q>>v&1)assert(!(adj[v]&q));int y=0;for(int j=0;j<len;j++)y+=!(ind[j]&q);
 assert(a==len&&b==y&&a<131073&&!need[a].empty()&&need[a][b]);need[a][b]=0;num--;counts[n]++;
 }assert(f.eof());}
 assert(!num);for(int n=0;n<=target;n++)if(counts[n])cout<<n<<" vertices: "<<counts[n]<<" verified\n";
}
