// Implicit nonnegative integer matrices for a fixed final cover (k<=4 here).
// Each accepted path is a constructor; --graphs prints the edge mask for small n.
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <string>
#include <vector>
using namespace std;
using M=uint32_t; using U=uint64_t;
int n,k;bool emit;int graph;vector<int> types;M bysize[5],visible[5],unseen[5],hits[16];
map<string,U> counts;string word;vector<int> action;
struct State{int j=0;array<M,6> ge{};M bad=0;}; // ge[i] flags T hit at least i times
int tau(const State& s){int deficit=0;for(int q=1;q<=s.j;q++){M candidates=bysize[q]&visible[s.j];for(int d=deficit+1;d<=q;d++){if(candidates&~s.ge[q-d+1])deficit=d;else break;}}return s.j-deficit;}
bool possible(const State& s,int left){ // removable optimization, not part of the matrices
    for(int q=1;q<=k;q++){
        int need=q-left;if(need>0&&(bysize[q]&~s.ge[need]))return false;
        if(need>=0&&(bysize[q]&s.bad&~s.ge[need+1]))return false;
    }return true;
}
int edge(int i,int j){if(j<i)swap(i,j);return j*(j-1)/2+i;}
U edges(){int pos[4],j=0;for(int i=0;i<n;i++)if(action[i]<0)pos[j++]=i;U g=0;
    for(int b=0;b<k;b++)for(int a=0;a<b;a++)if(graph>>edge(a,b)&1)g|=U(1)<<edge(pos[a],pos[b]);
    for(int i=0;i<n;i++)if(action[i]>=0)for(int a=0;a<k;a++)if(action[i]>>a&1)g|=U(1)<<edge(i,pos[a]);return g;}
void visit(const State& s,int i,int old){
    int left=n-i-(k-s.j);if(left<0||!possible(s,left))return;
    if(i==n){++counts[word];if(emit)cout<<"G "<<word<<' '<<edges()<<'\n';return;}
    auto step=[&](State z,int choice){int a=tau(z);word[i]=(a==old?'I':'S');action[i]=choice;visit(z,i+1,a);};
    if(s.j<k){auto z=s;++z.j;step(z,-1);}
    if(left>0)for(int x:types){auto z=s;M h=hits[x];for(int r=2;r<=k+1;r++)z.ge[r]|=s.ge[r-1]&h;
        z.ge[1]|=h;z.bad|=h&unseen[s.j];step(z,x);}
}
int main(int argc,char**argv){if(argc<3)return 2;n=atoi(argv[1]);k=atoi(argv[2]);emit=argc>3&&string(argv[3])=="--graphs";
    if(k<1||k>4||n<k||n>10)return 2; // bounded enumerator, not a mathematical order limit
    word.resize(n);action.resize(n);
    for(graph=0;graph<(1<<(k*(k-1)/2));graph++){
        bool ok=true;for(int a=0;a<k;a++)for(int b=0;b<a;b++)for(int c=0;c<b;c++)if((graph>>edge(a,b)&graph>>edge(a,c)&graph>>edge(b,c))&1)ok=false;if(!ok)continue;
        types.clear();for(int x=0;x<(1<<k);x++){bool ind=true;for(int b=0;b<k;b++)for(int a=0;a<b;a++)if((x>>b&x>>a&graph>>edge(a,b))&1)ind=false;if(ind)types.push_back(x);}
        fill(begin(bysize),end(bysize),0);fill(begin(visible),end(visible),0);fill(begin(unseen),end(unseen),0);fill(begin(hits),end(hits),0);
        for(int t:types)if(t){M bit=M(1)<<t;bysize[__builtin_popcount((unsigned)t)]|=bit;for(int j=0;j<=k;j++){
            int seen=(1<<j)-1;if(!(t&~seen))visible[j]|=bit;if(!(t&seen))unseen[j]|=bit;}
            for(int x:types)if(t&x)hits[x]|=bit;
        }
        visit(State{},0,0);
    }for(auto& [w,c]:counts)cout<<w<<' '<<c<<'\n';
}
