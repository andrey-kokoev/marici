// Reads one graph6 representative per exterior B, emits multiplicities grouped
// by number of pentagons q. No target-order graph is used to generate the tuples.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <string>
#include <vector>
using namespace std;using U=unsigned;using L=uint64_t;int pc(U t){return __builtin_popcount(t);}int m,n;U G[20],allow,slot[5];bool six;vector<U> four,five,types;vector<vector<unsigned char>> adj,diag;map<int,L>hist;string witness;
void ind(U rest,U s){int h=pc(s);if(h==4)four.push_back(s);if(h==5)five.push_back(s);if(h==6){six=true;return;}
    if(h<=3&&!(s&~allow))types.push_back(s);
    while(rest&&!six){int i=__builtin_ctz(rest);rest&=rest-1;ind(rest&~G[i],s|(1u<<i));}}
string encode(const U*g){string x(1,char(63+n));int z=0,l=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++){z=z*2+((g[i]>>j)&1);if(++l==6){x+=char(63+z);z=l=0;}}if(l)x+=char(63+(z<<(6-l)));return x;}
void emit(){int stab=0;for(int d:{1,4})for(int j=0;j<5;j++){
    int k=0;while(k<5&&slot[(j+d*k)%5]==slot[k])++k;if(k==5)++stab;else if(slot[(j+d*k)%5]<slot[k])return;}
    U g[20]={};for(int i=0;i<m;i++)g[i]=G[i];for(int i=0;i<5;i++){g[m+i]=slot[i]|(1u<<(m+(i+1)%5))|(1u<<(m+(i+4)%5));
        for(U s=slot[i];s;s&=s-1)g[__builtin_ctz(s)]|=1u<<(m+i);}
    if(witness.empty())witness=encode(g);
    int z=0; // enumerate paths u-i-j-v and count common neighbors of u,v.
    // Triangle-free: the fifth vertex cannot be either middle vertex.
    for(int i=0;i<n;i++)for(U b=g[i]&((1u<<i)-1);b;b&=b-1){int j=__builtin_ctz(b);
        for(U x=g[i]^(1u<<j);x;x&=x-1)for(U y=g[j]^(1u<<i);y;y&=y-1)z+=pc(g[__builtin_ctz(x)]&g[__builtin_ctz(y)]);}
    assert(z&&z%5==0&&10%stab==0);hist[z/5]+=10/stab;
}
void pick(int i,array<int,5>&ix){if(i==5){emit();return;}
    for(int j=i?ix[0]:0;j<(int)types.size();j++){
        bool ok=true;for(int k=0;k<i;k++)if(!(i-k==1||i-k==4?adj:diag)[ix[k]][j]){ok=false;break;}
        if(ok){ix[i]=j;slot[i]=types[j];pick(i+1,ix);}}
}
void solve(){m=n-5;U all=(1u<<m)-1,blocked=0,once=0;for(int j=0;j<m;j++){
    int d=pc(G[j]);if(d>5||d+2<n-14)return;if(d==5)blocked|=1u<<j;if(d==4)once|=1u<<j;}
    allow=all^blocked;four.clear();five.clear();types.clear();six=false;ind(all,0);if(six)return;
    types.erase(remove_if(types.begin(),types.end(),[](U p){return int(pc(p))+2<n-14||any_of(five.begin(),five.end(),[&](U t){return !(t&p);});}),types.end());sort(types.begin(),types.end());
    int h=types.size();if(!h)return;adj.assign(h,vector<unsigned char>(h));diag=adj;
    for(int j=0;j<h;j++)for(int i=0;i<=j;i++){
        U x=types[i],y=types[j];adj[i][j]=adj[j][i]=!(x&y);diag[i][j]=diag[j][i]=!(x&y&once)&&none_of(four.begin(),four.end(),[&](U t){return !(t&(x|y));});}
    array<int,5>ix;pick(0,ix);
}
int main(){string line;while(getline(cin,line)){if(line.empty())continue;m=line[0]-63;if(m<8||m>13)return 2;n=5+m;fill(G,G+20,0);int k=0;
    for(int j=1;j<m;j++)for(int i=0;i<j;i++,k++)if(((line.at(1+k/6)-63)>>(5-k%6))&1){G[i]|=1u<<j;G[j]|=1u<<i;}
    hist.clear();witness.clear();solve();if(hist.size()){cout<<line<<' '<<witness;for(auto [q,w]:hist)cout<<' '<<q<<':'<<w;cout<<'\n';}}
}
