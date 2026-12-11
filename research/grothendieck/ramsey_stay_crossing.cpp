// Coefficients for I^a S I^b from a specified three-cover graph.
// Input argv: its adjacency masks. Output r h j d w for
// w*a![z^a](exp(z)-1)^r (exp(z)-1-z)^h z^j * d^b.
#include <algorithm>
#include <array>
#include <cstdlib>
#include <iostream>
#include <map>
#include <vector>
using namespace std;
using Z=unsigned;using LL=long long;
int pc(Z s){return __builtin_popcount(s);}
int main(int argc,char**argv){int n=argc-1;if(n<4||n>7)return 2;Z v=1u<<n,all=2*v-1;vector<Z> g,I,M;int A=0;
 for(int i=0;i<n;i++)g.push_back(atoi(argv[i+1]));
 for(Z s=0;s<v;s++){bool ok=true;for(int i=0;i<n;i++)if((s>>i&1)&&(s&g[i]))ok=false;if(ok){I.push_back(s);A=max(A,pc(s));}}
 if(n-A!=3)return 2;for(auto s:I)if(pc(s)==A)M.push_back(s);
 map<array<int,4>,LL> raw;
 for(auto D:I){vector<Z> K=I;for(auto t:I)if(!(t&D))K.push_back(t|v);
    int ind[256]={};for(Z m=0;m<=all;m++)for(auto t:K)ind[m]+=!(t&~m);
    for(int mi=0;mi<int(M.size());mi++){
      vector<Z> P;for(auto s:I)if(!(s&M[mi])){P.push_back(s);if(!(s&D))P.push_back(s|v);}int l=P.size();if(l>16)return 3;
      auto touch=[&](Z t){Z mask=0;for(int i=0;i<l;i++)if(t&P[i])mask|=1u<<i;return mask;};
      vector<Z> prior;for(int j=0;j<mi;j++)prior.push_back(touch(M[j]));
      vector<pair<Z,Z>> top,over;for(auto t:K){if(pc(t)==A)top.emplace_back(touch(t),all^t);if(pc(t)==A+1)over.emplace_back(touch(t),all^t);}
      map<vector<Z>,vector<pair<int,int>>> memo;
      for(Z used=0;used<(1u<<l);used++){
        bool ok=true;for(auto m:prior)if(!(used&m)){ok=false;break;}if(!ok)continue;
        Z critical=0;vector<pair<Z,Z>> one;
        for(auto [h,c]:over){Z x=h&used;if(!x){ok=false;break;}if(!(x&(x-1))){critical|=x;one.emplace_back(x,c);}}if(!ok)continue;
        vector<Z> base;for(auto [h,c]:top)if(!(h&used))base.push_back(c);
        for(Z single=critical;;single=(single-1)&critical){vector<Z> comps=base;
            for(auto [x,c]:one)if(x&single)comps.push_back(c|(x<<(n+1)));
            // Fixed test order suffices as a cache key. The masks name the
            // unique early occurrence by its type, never by a fictitious copy.
            auto it=memo.find(comps);if(it==memo.end()){
                map<Z,int> U;for(auto c:comps){map<Z,int> delta{{c,1}};for(auto [x,w]:U)delta[x&c]-=w;
                    for(auto [x,w]:delta){U[x]+=w;if(!U[x])U.erase(x);}}
                map<int,int> by;for(auto [x,w]:U){Z core=x&all,ext=x>>(n+1);int d=ind[core];if(ext){if(pc(ext)!=1)return 4;d+=ind[core&~P[__builtin_ctz(ext)]];}by[d]+=w;}
                vector<pair<int,int>> coeff;for(auto p:by)if(p.second)coeff.push_back(p);it=memo.emplace(comps,coeff).first;
            }
            int j=pc(single),h=pc(critical)-j,r=pc(used)-h-j;for(auto [d,w]:it->second)raw[{r,h,j,d}]+=w;
            if(!single)break;
        }
      }
    }
 }
 for(auto [key,w]:raw)if(w)cout<<key[0]<<' '<<key[1]<<' '<<key[2]<<' '<<key[3]<<' '<<w<<'\n';
}
