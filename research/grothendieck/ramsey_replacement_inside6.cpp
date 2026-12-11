// Full check for alpha=13, six-vertex cover with at least one edge, order 19.
// Input: production b5. Stdout: a b internal_edge_mask inside_del outside_del
// and the thirteen distinct outside NEIGHBOR masks on the six cover vertices.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <numeric>
#include <vector>
using namespace std;
int pc(unsigned x){return __builtin_popcount(x);}int lo(unsigned x){return __builtin_ctz(x);}
constexpr int N=1<<19;int edgeid[6][6],e,adj[6],ind[64],wgt[64],chosen[13],dn[6];
vector<int> avail,subs[64],allowed[64];vector<vector<uint64_t>> holes(14001),above(N+1);
int minb[14001],hits,amax; long long rows,combos,gt13,checks,outtests;bool done[32768];
void record(int a,int b,int d,int p){
 auto &v=a>14000?above[a]:holes[a];if(v.empty())v.assign(1+a/64,0);uint64_t bit=1ull<<(b%64);
 if(a>14000){if(v[b/64]&bit)return;v[b/64]|=bit;}
 else{if(!(v[b/64]&bit))return;v[b/64]^=bit;}
 printf("%d %d %d %d %d",a,b,e,d,p);for(int t:chosen)printf(" %d",t);puts("");hits++;
}
void graph(int a){
 combos++;
 // alpha = max_{independent T} |T|+z_T. Larger alpha is covered by the five-cover calculation.
 for(int t:allowed[0])if(wgt[t]>(1<<(13-pc(t)))){gt13++;return;}
 for(int i=0;i<6;i++){
  if(wgt[1<<i]>(1<<(10+dn[i])))return;
  for(int j=0;j<i;j++)if(adj[i]==adj[j] && wgt[1<<i]==wgt[1<<j] && wgt[1<<i]==wgt[(1<<i)|(1<<j)])return;
 }
 // Positive cross degree follows from alpha<=13. Thus cross-side twins are impossible.
 // Two components meeting O would each need at least three cover vertices, allowing
 // only two distinct outside types. Every cover vertex meets O, so connected.
 amax=max(amax,a);int bm=a>14000?1:minb[a];if(bm>a)return;checks++;
 int zmask[64];bool built=false;
 for(int d=0;d<64;d++)if(ind[d]){
  int b0=0;for(int t:allowed[d])b0+=wgt[t];if(b0<bm)continue;record(a,b0,d,0);
  if(b0-4096<bm)continue;
  if(!built){for(int t=0;t<64;t++){int s=0;for(int j=0;j<13;j++)if(!(chosen[j]&t))s|=1<<j;zmask[t]=s;assert(wgt[t]==(1<<pc(s)));}built=true;}
  int m=zmask[d];for(int p=m;p;p=(p-1)&m){if(b0-8192+(1<<(13-pc(p)))<bm)continue;
    int b=0;for(int t:allowed[d])b+=1<<pc(zmask[t]&~p);record(a,b,d,p);outtests++;}
 }
}
void dfs(int j,int h,int a){if(h==13){graph(a);return;}
 for(int k=j;k<=(int)avail.size()-(13-h);k++){
  int w=avail[k],sum=a;chosen[h]=w;for(int t:subs[w^63]){if(ind[t])sum+=wgt[t];wgt[t]*=2;}
  dfs(k+1,h+1,sum);for(int t:subs[w^63])wgt[t]/=2;
 }}
long long choose(int n,int k){long long z=1;for(int i=1;i<=k;i++)z=z*(n+1-i)/i;return z;}
int main(int argc,char**argv){assert(argc==2);FILE*f=fopen(argv[1],"rb");assert(f);uint32_t hdr[3];assert(fread(hdr,4,3,f)==3&&hdr[0]==0x52424731&&hdr[1]==19&&hdr[2]==14000);
 for(int a=1;a<=14000;a++){holes[a].resize(1+a/64);assert(fread(holes[a].data(),8,holes[a].size(),f)==holes[a].size());minb[a]=a+1;for(unsigned i=0;i<holes[a].size();i++)if(holes[a][i]){minb[a]=64*i+__builtin_ctzll(holes[a][i]);break;}}
 assert(fgetc(f)==EOF);fclose(f);int ne=0;for(int j=0;j<6;j++)for(int i=0;i<j;i++)edgeid[i][j]=edgeid[j][i]=ne++;
 for(int s=0;s<64;s++)for(int t=s;t;t=(t-1)&s)subs[s].push_back(t);
 for(e=1;e<32768;e++)if(!done[e]){
  array<int,6> perm{0,1,2,3,4,5};do{int r=0;for(int j=0;j<6;j++)for(int i=0;i<j;i++)if(e>>edgeid[i][j]&1)r|=1<<edgeid[perm[i]][perm[j]];done[r]=true;}while(next_permutation(perm.begin(),perm.end()));
  fill(adj,adj+6,0);for(int i=0;i<6;i++)for(int j=0;j<6;j++)if(i!=j&&(e>>edgeid[i][j]&1))adj[i]|=1<<j;
  bool triangle=false;for(int i=0;i<6;i++){dn[i]=pc(adj[i]);for(int j=0;j<i;j++)if((adj[i]>>j&1)&&(adj[i]&adj[j]))triangle=true;}if(triangle)continue;
  avail.clear();int base=8192;for(int s=0;s<64;s++){ind[s]=!s||(ind[s&(s-1)]&&!(s&adj[lo(s)]));if(s&&ind[s])base++;if(pc(s)>=3&&ind[s])avail.push_back(s);}
  if(avail.size()<13)continue;rows++;for(int d=0;d<64;d++){allowed[d].clear();for(int t=0;t<64;t++)if(ind[t]&&!(d&t))allowed[d].push_back(t);}
  fill(wgt,wgt+64,1);wgt[0]=8192;auto before=combos;dfs(0,0,base);assert(combos-before==choose(avail.size(),13));
  fprintf(stderr,"H=%d types=%zu selections=%lld max_a_so_far=%d hits_so_far=%d\n",e,avail.size(),combos-before,amax,hits);fflush(stdout);
 }
 fprintf(stderr,"complete H_classes=%lld selections=%lld alpha_above_13=%lld checked_rows_instances=%lld outside_deletions_evaluated=%lld max_a=%d hits=%d\n",rows,combos,gt13,checks,outtests,amax,hits);
}
