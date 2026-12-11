// Test the 6+13 bipartite family against an order-19 binary band certificate.
// Outside types w are NON-neighbor masks of weight <=3. No repeats.
// Reduce only the selected weight-three types modulo the 720 cover permutations.
// With no second argument, stop on a hard hit. --all prints one source per hit pair.
// A list of verified a,b pairs instead skips those pairs and exhausts the rest.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <numeric>
#include <string>
#include <vector>
using namespace std;
int pc(unsigned x){return __builtin_popcount(x);} int low(unsigned x){return __builtin_ctz(x);}
int main(int argc,char**argv){
 assert(argc==2||argc==3);bool enumerate=argc==3;FILE*f=fopen(argv[1],"rb");assert(f);uint32_t h[3];assert(fread(h,4,3,f)==3&&h[0]==0x52424731&&h[1]==19&&h[2]==14000);
 vector<vector<uint64_t>> holes(14001);vector<char> relevant(14001);int bmin=14001,box=0;
 for(int a=1;a<=14000;a++){holes[a].resize(1+a/64);assert(fread(holes[a].data(),8,holes[a].size(),f)==holes[a].size());for(int j=0;j<(int)holes[a].size();j++)for(auto bits=holes[a][j];bits;bits&=bits-1){int b=j*64+__builtin_ctzll(bits);bmin=min(bmin,b);if(8192<=b&&b<=a&&a<=11806){relevant[a]=1;box++;}}}assert(fgetc(f)==EOF);fclose(f);assert(bmin==8031&&box==4623);
 if(enumerate && string(argv[2])!="--all"){FILE*in=fopen(argv[2],"r");assert(in);int a,b;while(fscanf(in,"%d%d",&a,&b)==2){assert(8192<=b&&b<=a&&a<=11806);holes[a][b/64]&=~(1ull<<(b%64));}assert(feof(in));fclose(in);}
 int hits=0;
 vector<int> tri,pair;int idx[64]={};for(int w=0;w<64;w++){if(pc(w)==3){idx[w]=tri.size();tri.push_back(w);}if(pc(w)==2)pair.push_back(w);}
 vector<array<int,20>> perm;array<int,6> p={0,1,2,3,4,5};do{array<int,20> z;for(int i=0;i<20;i++){int q=0;for(int j=0;j<6;j++)if(tri[i]>>j&1)q|=1<<p[j];z[i]=1<<idx[q];}perm.push_back(z);}while(next_permutation(p.begin(),p.end()));
 vector<int> variants[14];for(int k=0;k<=13;k++)for(int s=0;s<64;s++)if(pc(s)+k==12||pc(s)+k==13)variants[k].push_back(s);
 vector<array<int,6>> deg(1<<15);for(int m=1;m<(1<<15);m++){deg[m]=deg[m&(m-1)];int w=pair[low(m)];deg[m][low(w)]++;deg[m][low(w&(w-1))]++;}
 vector<int> subset[64];for(int r=0;r<64;r++)for(int w=r;w;w=(w-1)&r)subset[r].push_back(w);
 vector<char> seen(1<<20);uint64_t total=0, reps=0, hard_candidates=0;
 for(int tmask=0;tmask<(1<<20);tmask++){
  int t=pc(tmask);if(t>13||seen[tmask])continue;int orbit=0;for(auto &map:perm){int r=0;for(int x=tmask;x;x&=x-1)r|=map[low(x)];if(!seen[r]){seen[r]=1;orbit++;}}reps++;
  int z[64]={};for(int x=tmask;x;x&=x-1)for(int w:subset[tri[low(x)]])z[w]++;
  int base=8192+63+t, mult[15];for(int i=0;i<15;i++){mult[i]=1<<z[pair[i]];base+=mult[i]-1;}
  vector<int> pairadd(1<<15);for(int m=1;m<(1<<15);m++)pairadd[m]=pairadd[m&(m-1)]+mult[low(m)];
  for(int m=0;m<(1<<15);m++){
   int k=t+pc(m);if(k>13||k<6)continue;total+=(uint64_t)orbit*variants[k].size();
   int a0=base+pairadd[m],v[6],bad=0;bool reject=false;for(int i=0;i<6;i++){int d=z[1<<i]+deg[m][i];if(d>10){reject=true;break;}if(d==10)bad|=1<<i;v[i]=1<<d;a0+=v[i]-1;}if(reject)continue;
   int ls[8]={},rs[8]={};for(int u=1;u<8;u++){ls[u]=ls[u&(u-1)]+v[low(u)];rs[u]=rs[u&(u-1)]+v[3+low(u)];}
   int subsum[64];bool cached=false;
   for(int s:variants[k]){
    if(s&bad)continue;int a=a0+ls[s&7]+rs[s>>3];assert(a<=11806);if(!relevant[a])continue;hard_candidates++;
    if(!cached){subsum[0]=8192;for(int w=1;w<64;w++)subsum[w]=1<<z[w];for(int i=0;i<6;i++)subsum[1<<i]=v[i];for(int x=m;x;x&=x-1)subsum[pair[low(x)]]*=2;
     for(int i=0;i<6;i++)for(int r=0;r<64;r++)if(r>>i&1)subsum[r]+=subsum[r^(1<<i)];cached=true;assert(subsum[63]==a0);}
    for(int r=0;r<64;r++){
     int u=r&s,b=subsum[r]+ls[u&7]+rs[u>>3];if(!((holes[a][b/64]>>(b%64))&1))continue;
     vector<int> ts;for(int x=tmask;x;x&=x-1)ts.push_back(tri[low(x)]);for(int x=m;x;x&=x-1)ts.push_back(pair[low(x)]);for(int x=s;x;x&=x-1)ts.push_back(1<<low(x));if(ts.size()==12)ts.push_back(0);assert(ts.size()==13);
     // Require distinct inside neighborhoods as well. Connectivity follows:
     // two components would each use three cover vertices, allowing only two outside types.
     int adj[6]={};for(int j=0;j<13;j++)for(int i=0;i<6;i++)if(!(ts[j]>>i&1))adj[i]|=1<<j;
     bool ok=true;for(int i=0;i<6;i++){assert(pc(adj[i])>=3);for(int j=0;j<i;j++)if(adj[i]==adj[j])ok=false;}if(!ok)continue;
     printf("%d %d %d",a,b,r^63);for(int w:ts)printf(" %d",w);puts("");if(!enumerate)return 0;hits++;holes[a][b/64]&=~(1ull<<(b%64));
    }
   }
  }
 }
 assert(total==25518731280ULL);fprintf(stderr,"complete: %d distinct hits, %llu labelled families, %llu triple orbits, %llu candidate selections before twin test\n",hits,(unsigned long long)total,(unsigned long long)reps,(unsigned long long)hard_candidates);
}
