// Fixed marked pentagon, exterior graph B. No destination catalogue.
// Default: derive the 13 possible exterior shapes at m=5. --exterior: read
// m, labeling multiplicity, and the m adjacency masks of a smaller graph per line.
#include <algorithm>
#include <array>
#include <cstdlib>
#include <iostream>
#include <map>
#include <set>
#include <string>
#include <vector>
using namespace std;
int pc(int x){return __builtin_popcount((unsigned)x);}int bit(int i,int j){if(i>j)swap(i,j);return 1<<(j*(j-1)/2+i);}
int m,Q[14],H[9],S[9],load[5],orb;vector<int> types,tests[9];map<int,long long>buckets;
void emit(){// trace(A^5)/10: in a triangle-free simple graph every closed 5-walk is a cycle.
    int n=5+m,g[14],common[14][14];copy(Q,Q+5,g);for(int i=0;i<m;i++){g[5+i]=S[i]|(H[i]<<5);for(int j=0;j<5;j++)if(S[i]>>j&1)g[j]|=1<<(5+i);}
    int z=0;for(int i=0;i<n;i++)for(int j=0;j<n;j++)common[i][j]=pc(g[i]&g[j]);
    for(int i=1;i<n;i++)for(int j=0;j<i;j++)if(g[i]>>j&1)for(int x=0;x<n;x++)z+=common[i][x]*common[j][x];
    if(!z||z%5)abort();buckets[z/5]+=orb;
}
void rows(int i){if(i==m){emit();return;}
    // All degrees <=4, and all nonneighbor sets have <=8 vertices (alpha<=3).
    int forbidden=0;for(int j=0;j<5;j++)if(load[j]==2)forbidden|=1<<j;
    for(int j=0;j<i;j++)if(H[i]>>j&1)forbidden|=S[j];
    for(int s:types){int d=pc(H[i])+pc(s);if(s&forbidden||d>4||d<m-4)continue;S[i]=s;bool ok=true;
        for(int t:tests[i]){int u=0;for(int j=0;j<=i;j++)if(t>>j&1)u|=S[j];int rem=31^u;
            if(pc(t)==4){if(rem)ok=false;}else if(pc(rem)>2||(pc(rem)==2&&!(Q[__builtin_ctz(rem)]&rem)))ok=false;
            if(!ok)break;
        }if(ok){for(int j=0;j<5;j++)load[j]+=(s>>j)&1;rows(i+1);for(int j=0;j<5;j++)load[j]-=(s>>j)&1;}
    }
}
void process(){if(m>8)return; // order 14 would require degree >=5
    for(auto&v:tests)v.clear();for(int t=1;t<(1<<m);t++)if(pc(t)>=3){bool ok=true;for(int i=0;i<m;i++)if((t>>i&1)&&(H[i]&t))ok=false;if(ok){if(pc(t)>4)return;tests[31-__builtin_clz(t)].push_back(t);}}
    rows(0);
}
int main(int argc,char**argv){
    for(int i=0;i<5;i++)Q[i]=1<<((i+1)%5)|1<<((i+4)%5);
    for(int s=0;s<32;s++){bool ok=true;for(int i=0;i<5;i++)if((s>>i&1)&&(Q[i]&s))ok=false;if(ok)types.push_back(s);}
    if(argc==2&&string(argv[1])=="--exterior"){while(cin>>m>>orb){if(m<5||m>9)return 2;for(int i=0;i<m;i++)if(!(cin>>H[i]))return 2;process();}}
    else if(argc==1){m=5;set<int>seen;int classes=0;for(int mask=1;mask<1024;mask++){
        if(seen.count(mask))continue;fill(H,H+5,0);for(int j=1;j<5;j++)for(int i=0;i<j;i++)if(mask&bit(i,j)){H[i]|=1<<j;H[j]|=1<<i;}
        bool tri=false;for(int i=0;i<5;i++)for(int j=0;j<i;j++)if((H[i]>>j&1)&&(H[i]&H[j]))tri=true;if(tri)continue;
        array<int,5>p={0,1,2,3,4};set<int>orbit;do{int a=0;for(int j=1;j<5;j++)for(int i=0;i<j;i++)if(mask&bit(i,j))a|=bit(p[i],p[j]);orbit.insert(a);}while(next_permutation(p.begin(),p.end()));seen.insert(orbit.begin(),orbit.end());orb=orbit.size();classes++;process();
    }if(classes!=13)return 2;}else return 2;
    for(auto [q,w]:buckets)cout<<q<<' '<<w<<'\n';
}
