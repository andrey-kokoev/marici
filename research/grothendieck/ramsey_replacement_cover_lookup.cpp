// Targeted positive search. Bipartite graphs with c<=4 cover vertices,
// nonnegative multiplicities on the 2^c outside types. Also test the lift
// that adds one vertex on a distinguished independent set (b,a-b)->(a,b).
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <vector>
using namespace std;
struct Job{int a,b,inv;bool done=false;};
int n,ceiling,c,r,N,full,ms[16],z[16],rhs[16],row[16],masks[16],cnt=0,openrows=0;
map<int,map<int,vector<int>>> lookup;vector<Job> jobs;
void test(){if(!cnt)return;int x=0;for(int w=0;w<N;w++)x+=1<<z[w];auto idx=lookup.find(x);if(idx==lookup.end())return;
 auto& ys=idx->second;bool useful=false;for(auto&[y,ids]:ys)for(int i:ids)if(!jobs[i].done&&r+c+jobs[i].inv<n){useful=true;break;}if(!useful)return;
 int j=0;for(int w=0;w<N;w++)for(int k=0;k<ms[w];k++)row[j++]=w;
 for(int w=0;w<N;w++){int m=0;for(int k=0;k<r;k++)if(!(w&~row[k]))m|=1<<k;masks[w]=m;}
 auto hit=[&](int y,int i,int p){auto it=ys.find(y);if(it==ys.end())return;for(int k:it->second){auto &job=jobs[k];if(job.done||r+c+job.inv>=n)continue;job.done=true;cnt--;printf("%d %d %d %d %d",job.a,job.b,job.inv,c,r);for(int k=0;k<N;k++)printf(" %d",ms[k]);printf(" %d %d\n",i,p);}};
 // Try all deletions of inside vertices alone first.
 for(int i=0;i<N;i++){int y=1<<r;for(int w=full^i;w;w=(w-1)&(full^i))y+=1<<z[w];hit(y,i,0);}
 // Test outside-containing deletions only if a requested y can fit.
 bool more=false;for(auto&[y,ids]:ys)if(y<=x-(1<<(r-1)))for(int k:ids)if(!jobs[k].done && r+c+jobs[k].inv<n)more=true;
 if(!more)return;
 for(int i=0;i<N;i++){int m=masks[i];for(int p=m;p;p=(p-1)&m){int y=1<<(r-__builtin_popcount((unsigned)p));for(int w=full^i;w;w=(w-1)&(full^i))y+=1<<__builtin_popcount((unsigned)(masks[w]&~p));hit(y,i,p);}}
}
void search(int w,int left){if(!cnt)return;if(w<0){if(!left)test();return;}
 // Ordering the four largest (codimension one) multiplicities breaks some
 // cover label symmetry. Every table still has a representative.
 int vmax=left; if(__builtin_popcount((unsigned)w)==c-1){for(int v=w+1;v<N;v++)if(__builtin_popcount((unsigned)v)==c-1){vmax=min(vmax,ms[v]);break;}}
 for(int k=0;k<=vmax;k++){ms[w]=k;if(w||!left||k==left)search(w-1,left-k);if(k<vmax){int t=w;while(true){z[t]++;if(!t)break;t=(t-1)&w;}}}
 int t=w;while(true){z[t]-=vmax;if(!t)break;t=(t-1)&w;}
}
int main(int argc,char**argv){assert(argc==5);n=atoi(argv[1]);ceiling=atoi(argv[2]);int maxc=atoi(argv[3]),maxr=atoi(argv[4]);assert(maxc<=4&&maxr<=16);int a,b;
 while(scanf("%d%d",&a,&b)==2){if(a>ceiling)continue;int i=jobs.size();jobs.push_back({a,b,0});lookup[a][b].push_back(i);if(b<a && a-b<=b){jobs.push_back({a,b,1});lookup[b][a-b].push_back(i+1);}}
 // There can be an independent direct and inverse certificate for a target.
 cnt=jobs.size();for(c=2;c<=maxc;c++){N=1<<c;full=N-1;for(r=1;r<=min(n-1-c,maxr);r++){if((1<<r)>ceiling)break;search(full,r);fflush(stdout);fprintf(stderr,"c=%d r=%d requests remaining %d\n",c,r,cnt);}}}
