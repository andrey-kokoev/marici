// Catalogue mode for orders up to 15. One process per graph6 shard.
// Output: a b bits (1 smaller order, 2 reducible, 4 irreducible).
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
#ifdef _MSC_VER
#include <bit>
#define __builtin_clz(x) std::countl_zero(static_cast<unsigned>(x))
#define __builtin_ctz(x) std::countr_zero(static_cast<unsigned>(x))
#define __builtin_popcount(x) std::popcount(static_cast<unsigned>(x))
#endif
using namespace std;
struct Test {
    int n,adj[15]{},sets[32768]; uint16_t memo[32768];
    bool hard_only=false;
    unsigned long long processed=0;
    int rank(int s){
        if(memo[s])return memo[s];
        int v=31-__builtin_clz(s), r=s^(1<<v);
        return memo[s]=rank(r)+rank(r&~adj[v]);
    }
    int decode(const string& g,int target){
        n=g.at(0)-63;assert(n<=target && n>=0 && g.size()==size_t(1+(n*(n-1)/2+5)/6));
        fill(adj,adj+n,0);int j=0;
        for(int v=1;v<n;v++)for(int u=0;u<v;u++,j++)if(((g[1+j/6]-63)>>(5-j%6))&1){adj[v]|=1<<u;adj[u]|=1<<v;}
        int full=(1<<n)-1, bit=1;
        if(n==target){
            bit=4;for(int v=0;v<n;v++)if(__builtin_popcount((unsigned)adj[v])<=2 || find(adj,adj+v,adj[v])!=adj+v){bit=2;break;}
            if(bit==4){int reached=1,q=1;while(q){int v=__builtin_ctz(q);q&=q-1;int more=adj[v]&~reached;reached|=more;q|=more;}if(reached!=full)bit=2;}
        }
        return bit;
    }
    void run(const string& g,int target,vector<vector<uint8_t>>& flags){
        count_graph(decode(g,target),flags);
    }
    void count_graph(int bit,vector<vector<uint8_t>>& flags){
        if(hard_only && bit!=4)return;
        int full=(1<<n)-1;
        processed++;
        int len=1;sets[0]=0;
        for(int v=0;v<n;v++){int end=len;for(int h=0;h<end;h++)if(!(adj[v]&sets[h]))sets[len++]=sets[h]|(1<<v);}
        if(flags[len].empty())flags[len].resize(len+1);
        auto row=flags[len].data();
        fill(memo,memo+full+1,0);memo[0]=1;
        for(int h=0;h<len;h++)row[rank(full^sets[h])]|=bit;
    }
};
#ifndef REPLACEMENT_NO_MAIN
int main(int argc,char**argv){assert(argc==2 || (argc==3 && string(argv[2])=="--hard-only"));int n=stoi(argv[1]);assert(1<=n&&n<=15);ios::sync_with_stdio(false);cin.tie(nullptr);int stride=(1<<n)+1;vector<vector<uint8_t>> flags(stride);Test test;test.hard_only=argc==3;string g;unsigned long long count=0;while(getline(cin,g)){if(!g.empty()&&g.back()=='\r')g.pop_back();test.run(g,n,flags);count++;}if(test.hard_only)cerr<<"irreducible graphs: "<<test.processed<<'\n';cout<<"0 0 "<<count<<'\n';for(int a=1;a<stride;a++)for(int b=1;b<(int)flags[a].size();b++)if(auto f=flags[a][b])cout<<a<<' '<<b<<' '<<int(f)<<'\n';}
#endif
