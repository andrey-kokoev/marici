// Two stays from a named old graph. The counting cut is after the first S.
// Usage: pair-cross r adjacency_masks... [--graphs]. Only the verifier has a length limit.
#include <algorithm>
#include <array>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <vector>
using namespace std;using U=unsigned __int128;using L=uint64_t;using M=unsigned;
int n,r,A,e;bool emit;M all,G[9];vector<M>I,Htypes;vector<vector<int>> perms;
int pc(M s){return __builtin_popcount(s);}int edge(int a,int b){if(b<a)swap(a,b);return b*(b-1)/2+a;}
struct State{U g1=0,g2=0,g3=0,bad=0;int j=0;bool operator<(const State&o)const{return tie(j,g1,g2,g3,bad)<tie(o.j,o.g1,o.g2,o.g3,o.bad);}};
U cells[3][3],future[3],ec[3];struct Act{M type;U hit;};vector<Act> acts;
M D[2];int between;L mult;map<State,L> cuts[10];map<pair<int,int>,array<L,3>> result;int action[10];L cutpaths=0,cutstates=0;
int deficit(const State&s){auto c=cells[s.j];if(c[0]&~s.g1)return 0;
 if((c[1]&~s.g1)||(c[0]&~s.g2))return 1;
 if((c[2]&~s.g1)||(c[1]&~s.g2)||(c[0]&~s.g3))return 2;return 3;}
bool possible(const State&s,int left){if(left<0)return false;U ge[]={~U(0),s.g1,s.g2,s.g3};for(int q=1;q<=e;q++){
 int need=q-left;if(need>0&&(ec[q]&~ge[need]))return false;if(need>=0&&(ec[q]&s.bad&~ge[need+1]))return false;}return true;}
L edges(){L g=0;int pos[2],j=0;for(int i=0;i<r;i++)if(action[i]<0)pos[j++]=n+i;
 for(int u=0;u<n;u++)for(int v=0;v<u;v++)if(G[u]>>v&1)g|=L(1)<<edge(u,v);
 for(int t=0;t<e;t++)for(int v=0;v<n;v++)if(D[t]>>v&1)g|=L(1)<<edge(pos[t],v);
 if(between)g|=L(1)<<edge(pos[0],pos[1]);
 for(int i=0;i<r;i++)if(action[i]>=0)for(int z=0;z<n+e;z++)if(action[i]>>z&1)g|=L(1)<<edge(n+i,z<n?z:pos[z-n]);return g;}
void walk(const State&s,int i,int old,int first,int second,L w){
 int left=r-i-e+s.j;if(2-old>r-i||!possible(s,left))return;
 if(i==r){result[{first,second}][e]+=w;if(emit)cout<<"G "<<first<<' '<<second<<' '<<e<<' '<<edges()<<'\n';return;}
 auto go=[&](const State&z,int choice){int f=deficit(z);if(f>2||2-f>r-i-1)return;action[i]=choice;
    if(!emit&&old==0&&f==1){cuts[i+1][z]+=w;return;}
    walk(z,i+1,f,(old==0&&f==1)?i:first,(old==1&&f==2)?i:second,w);};
 if(s.j<e){State z=s;++z.j;go(z,-1);}
 if(left>0)for(auto a:acts){State z=s;z.g3|=a.hit&s.g2;z.g2|=a.hit&s.g1;z.g1|=a.hit;z.bad|=a.hit&future[s.j];go(z,a.type);}
}
void chart(){
 Htypes.clear();for(M t:I)for(M x=0;x<(1u<<e);x++){
    if(x==3&&between)continue;bool ok=true;for(int z=0;z<e;z++)if((x>>z&1)&&(t&D[z]))ok=false;if(ok)Htypes.push_back(t|(x<<n));}
 for(auto &row:cells)fill(begin(row),end(row),U(0));fill(future,future+3,U(0));fill(ec,ec+3,U(0));
 vector<M> tests;for(M t:Htypes){M x=t>>n;bool keep=false;for(int j=0;j<=e;j++)if(x<(1u<<j)&&A+j-pc(t)<=2)keep=true;
    if((t&all)==0&&x)keep=true;if(keep)tests.push_back(t);}
 if(tests.size()>128){cerr<<"verifier mask capacity exceeded\n";exit(3);}
 for(int i=0;i<int(tests.size());i++){M t=tests[i],x=t>>n;U bit=U(1)<<i;
   for(int j=0;j<=e;j++){int q=A+j-pc(t);if(x<(1u<<j)&&q>=0&&q<=2)cells[j][q]|=bit;
    if(!(t&all)&&x&&!(x&((1u<<j)-1)))future[j]|=bit;}
   if(!(t&all)&&x)ec[pc(x)]|=bit;}
 acts.clear();for(M p:Htypes){U h=0;for(int i=0;i<int(tests.size());i++)if(p&tests[i])h|=U(1)<<i;acts.push_back({p,h});}
 walk(State{},0,0,-1,-1,mult);
 if(!emit)for(int i=1;i<r;i++){cutstates+=cuts[i].size();for(auto &[s,w]:cuts[i]){cutpaths+=w;walk(s,i,1,i-1,-1,w);}cuts[i].clear();}
}
int main(int argc,char**argv){emit=argc>2&&string(argv[argc-1])=="--graphs";n=argc-2-int(emit);if(n<1||n>7)return 2;r=atoi(argv[1]);if(r<2||r>8||n+r>11)return 2;all=(1u<<n)-1;
 for(int i=0;i<n;i++)G[i]=atoi(argv[2+i]);for(M t=0;t<=all;t++){bool ok=true;for(int i=0;i<n;i++)if((t>>i&1)&&(G[i]&t))ok=false;if(ok){I.push_back(t);A=max(A,pc(t));}}
 vector<int> p(n);for(int i=0;i<n;i++)p[i]=i;
 auto ren=[&](M x,const vector<int>&pp){M z=0;for(int i=0;i<n;i++)if(x>>i&1)z|=1u<<pp[i];return z;};
 do{bool ok=true;for(int i=0;i<n;i++)if(ren(G[i],p)!=G[p[i]])ok=false;if(ok)perms.push_back(p);}while(next_permutation(p.begin(),p.end()));
 for(e=0;e<=2;e++){
    // cover size two needs at least four new vertices in a triangle-free graph
    if(e==2&&r<4)continue;for(auto x:I){if(!e&&x)continue;for(auto y:I){if(e<2&&y)continue;
       D[0]=x;D[1]=y;mult=1;
       if(!emit){vector<pair<M,M>> orbit;for(auto &pp:perms)orbit.emplace_back(ren(x,pp),ren(y,pp));sort(orbit.begin(),orbit.end());if(orbit.front()!=make_pair(x,y))continue;mult=unique(orbit.begin(),orbit.end())-orbit.begin();}
       for(between=0;between<=int(e==2&&!(x&y));between++)chart();}}
 }for(auto &[ij,z]:result)cout<<ij.first<<' '<<ij.second<<' '<<z[0]<<' '<<z[1]<<' '<<z[2]<<'\n';
 if(!emit)cout<<"cut "<<cutpaths<<' '<<cutstates<<'\n';
}
