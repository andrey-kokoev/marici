// Positive strict-path expansion. Usage: program k strict_length_bound.
// Each output line: multiplicity then one increasing list of loop rates per gap.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <string>
#include <vector>
using namespace std;
using M=uint32_t;using U=unsigned __int128; // even 64*17^24 < 2^128
string dec(U x){string s;do{s.push_back(char('0'+x%10));x/=10;}while(x);reverse(s.begin(),s.end());return s;}
struct State {int j=0;array<M,6> ge{};M bad=0;};
int k,limit;M size_mask[5],visible[5],future[5],hits[16];vector<int> types;
map<string,U> terms;string key; // bytes 1..16 for rates, 0 for an S
int tau(const State& s){int d=0;for(int q=1;q<=s.j;q++)for(int a=q;a>d;a--)if(visible[s.j]&size_mask[q]&~s.ge[q-a+1]){d=a;break;}return s.j-d;}
int edge(int a,int b){return b*(b-1)/2+a;}
void visit(const State& s,int length,int old){
    // Only strict outside actions add new hits. A self-loop cannot help a deficient test.
    int left=limit-length-(k-s.j);if(left<0)return;
    for(int q=1;q<=k;q++){
        int need=q-left;if(need>0&&(size_mask[q]&~s.ge[need]))return;
        if(need>=0&&(size_mask[q]&s.bad&~s.ge[need+1]))return;
    }
    M live=0;for(int q=1;q<=k;q++)live|=size_mask[q]&~s.ge[q+1];
    int loops=0;for(int x:types)loops+=!(hits[x]&live);
    key.push_back(char(loops));
    if(s.j==k&&old==k){bool ok=true;for(int q=1;q<=k;q++)if(size_mask[q]&s.bad&~s.ge[q+1])ok=false;
        if(ok)terms[key]++;}
    if(length<limit){
        auto step=[&](const State& z){int a=tau(z);if(a!=old)key.push_back(0);visit(z,length+1,a);if(a!=old)key.pop_back();};
        if(s.j<k){State z=s;++z.j;step(z);}
        if(left>0)for(int x:types)if(M h=hits[x]&live){State z=s;z.ge[1]|=h;
            for(int r=2;r<=k+1;r++)z.ge[r]|=s.ge[r-1]&h;z.bad|=h&future[s.j];step(z);}
    }key.pop_back();
}
int main(int argc,char**argv){if(argc!=3)return 2;k=atoi(argv[1]);limit=atoi(argv[2]);if(k<1||k>4||limit<k||limit>k*(k+2))return 2;
    for(int H=0;H<1<<(k*(k-1)/2);H++){
        bool tri=false;for(int c=0;c<k;c++)for(int b=0;b<c;b++)for(int a=0;a<b;a++)tri|=bool((H>>edge(a,b)&H>>edge(a,c)&H>>edge(b,c))&1);if(tri)continue;
        types.clear();for(int x=0;x<(1<<k);x++){bool bad=false;for(int b=0;b<k;b++)for(int a=0;a<b;a++)bad|=bool((x>>a&x>>b&H>>edge(a,b))&1);if(!bad)types.push_back(x);}
        fill(begin(size_mask),end(size_mask),0);fill(begin(visible),end(visible),0);fill(begin(future),end(future),0);fill(begin(hits),end(hits),0);
        for(int t:types)if(t){M b=M(1)<<t;size_mask[__builtin_popcount((unsigned)t)]|=b;for(int j=0;j<=k;j++){int f=(1<<j)-1;if(!(t&~f))visible[j]|=b;if(!(t&f))future[j]|=b;}
            for(int x:types)if(x&t)hits[x]|=b;}
        visit(State{},0,0);
    }
    for(auto& [s,c]:terms){cout<<dec(c)<<' ';bool sep=false;for(char x:s){if(!x){cout<<' ';sep=false;}else{if(sep)cout<<',';cout<<int(x);sep=true;}}cout<<'\n';}
}
