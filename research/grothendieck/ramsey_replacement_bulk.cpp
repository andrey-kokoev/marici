// Positive band certificate. A set bit means an *uncovered* pair in the band.
// Bits may be cleared only for an old certified pair or an explicit twin lift.
// All file IO is checked; binary payload is little endian uint64 rows.
#include <algorithm>
#include <bit>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
struct Band{
    uint32_t n=0,limit=0;vector<vector<uint64_t>> bits;vector<int> cnt;
    void alloc(){assert(n>=18&&n<=21&&limit<131072);bits.resize(limit+1);cnt.assign(limit+1,0);for(unsigned a=1;a<=limit;a++)bits[a].resize(1+a/64);}
    void io(FILE*f,bool wr){assert(f);auto arr=[&](void*p,size_t sz,size_t len){size_t z=wr?fwrite(p,sz,len,f):fread(p,sz,len,f);assert(z==len);};uint32_t magic=0x52424731;arr(&magic,4,1);assert(magic==0x52424731);arr(&n,4,1);arr(&limit,4,1);if(!wr)alloc();for(unsigned a=1;a<=limit;a++){arr(bits[a].data(),8,bits[a].size());if(!wr)for(auto w:bits[a])cnt[a]+=popcount(w);}if(!wr)assert(fgetc(f)==EOF);assert(fclose(f)==0);}
    bool hit(int a,int b){if(a>(int)limit||!cnt[a])return false;auto &v=bits[a][b/64];uint64_t bit=1ull<<(b%64);if(!(v&bit))return false;v^=bit;--cnt[a];return true;}
    void old(int a,int b){hit(a,b);hit(2*a,b);hit(2*a,2*b);}
    void readOld(const char*path){FILE*f=fopen(path,"r");assert(f);int a,b;while(fscanf(f,"%d%d",&a,&b)==2){assert(a>=b && b>=1);old(a,b);}assert(feof(f));fclose(f);}
    void init(int k,int lim,int prev){n=k;limit=lim;alloc();for(int a=prev+1;a<=lim;a++){for(int b=k+5;b<=a-k;b++){bits[a][b/64]|=1ull<<(b%64);cnt[a]++;}bits[a][a/64]|=1ull<<(a%64);cnt[a]++;}
        // The previous complete interval also gives disjoint-isolate lifts.
        int minold=1+k-1+(k-1)*(k-2)/2-(k-1)*(k-1)/4;
        for(int a=max(minold,prev/2);a<=prev && 2*a<=lim;a++){for(int b=k+4;b<=a-(k-1);b++)old(a,b);old(a,a);}}
    void stats()const{uint64_t holes=0;int first=0;for(unsigned a=1;a<=limit;a++){holes+=cnt[a];if(cnt[a]&&!first)first=a;}cerr<<"order "<<n<<": cutoff "<<(first?first-1:limit)<<"; holes "<<holes<<"; limit "<<limit<<'\n';}
};
static int adj[16],ind[65536],rk[65536];
int main(int argc,char**argv){assert(argc>=3);string mode=argv[1];Band h;
 if(mode=="init"){assert(argc>=6);h.init(atoi(argv[2]),atoi(argv[3]),atoi(argv[4]));for(int i=6;i<argc;i++)h.readOld(argv[i]);h.io(fopen(argv[5],"wb"),true);}
 else{h.io(fopen(argv[2],"rb"),false);
 if(mode=="merge"){assert(argc>=5);for(int i=4;i<argc;i++){Band s;s.io(fopen(argv[i],"rb"),false);assert(h.n==s.n&&h.limit==s.limit);for(unsigned a=1;a<=h.limit;a++){h.cnt[a]=0;for(unsigned j=0;j<h.bits[a].size();j++){h.bits[a][j]&=s.bits[a][j];h.cnt[a]+=popcount(h.bits[a][j]);}}}h.io(fopen(argv[3],"wb"),true);}
 else if(mode=="transfer"){assert(argc==4);int a,b,k,e,p,q,r,s,x,y,order;while(cin>>a>>b>>k>>e>>p>>q>>r>>s>>x>>y>>order){assert(x>=y&&y>0&&p*x+q*y==a&&r*x+s*y==b&&order+k+(e?0:1)<=(int)h.n);h.hit(a,b);h.hit(a,a);}assert(cin.eof());h.io(fopen(argv[3],"wb"),true);}
 else if(mode=="inherit"){ assert(argc==5);Band s;s.io(fopen(argv[4],"rb"),false);assert(s.n<h.n);int k=s.n;
 for(unsigned a=1+k+k*(k-1)/2-k*k/4;a<=s.limit;a++)for(unsigned b=k+5;b<=a;b++)if((b==a||b+k<=a)&&!((s.bits[a][b/64]>>(b%64))&1)){
 h.old(a,b);
 if(s.n+1<h.n){h.hit(a+b,a);h.hit(a+b,2*b);h.hit(a+b,a+b);h.hit(3*a,2*b);h.hit(3*a,3*b);h.hit(4*a,4*b);h.hit(4*a,2*b);h.hit(4*a,b);}
 for(int t=2;t<=(int)(h.n-s.n);t++){int nv=a+((1<<t)-1)*b;h.hit(nv,(1<<t)*b);for(int l=0;l<=t;l++)h.hit(nv,a+((1<<l)-1)*b);}}
 h.io(fopen(argv[3],"wb"),true);}
 else if(mode=="holes"){ for(unsigned a=0;a<=h.limit;a++)if(h.cnt[a])for(unsigned b=1;b<=a;b++)if((h.bits[a][b/64]>>(b%64))&1)cout<<a<<' '<<b<<'\n';}
 else if(mode=="lift" || mode=="two"){assert(argc==4);ios::sync_with_stdio(false);cin.tie(nullptr);string g;while(getline(cin,g)){int n=g[0]-63;assert(n>0&&n<=16&&n+2<=(int)h.n);int j=0;fill(adj,adj+n,0);for(int v=1;v<n;v++)for(int u=0;u<v;u++,j++)if((g[1+j/6]-63)>>(5-j%6)&1){adj[u]|=1<<v;adj[v]|=1<<u;}
 int len=1;ind[0]=0;for(int v=0;v<n;v++){int end=len;for(int u=0;u<end;u++)if(!(adj[v]&ind[u]))ind[len++]=ind[u]|(1<<v);}
 // Find eligible type counts once per graph. This avoids most rank tables
 // when only a few first-coordinate rows still need witnesses.
 if(mode=="two"){
 int full=(1<<n)-1;rk[0]=1;for(int s=1;s<=full;s++){int r=s&(s-1);rk[s]=rk[r]+rk[r&~adj[__builtin_ctz(s)]];}
 for(int i=0;i<len;i++)for(int j=0;j<=i;j++){
 int u=ind[i],v=ind[j],y=rk[full^u],z=rk[full^v],w=rk[full^(u|v)];
 for(int t=1;t<=(int)h.n-n-1;t++){int f=(1<<t)-1,base=len+f*y,scale=z+f*w;
 for(int s=1;s+t<=(int)h.n-n;s++){int g=(1<<s)-1,a=base+g*scale;if(a>(int)h.limit)break;if(!h.cnt[a] || (s==1 && t==1 && n+2==(int)h.n))continue;
 for(int l=0;l<len;l++){int q=ind[l],x=rk[full^q],yc=rk[full^(u|q)],zc=rk[full^(v|q)],wc=rk[full^(u|v|q)];
 for(int i2=(u&q)?t:0;i2<=t;i2++){int f2=(1<<i2)-1,b0=x+f2*yc,bs=zc+f2*wc;
 for(int j2=(v&q)?s:0;j2<=s;j2++)h.hit(a,b0+((1<<j2)-1)*bs);}} }}}
 continue;}
 vector<pair<int,int>> jobs;for(int t=1;t<=(int)h.n-n;t++){int fac=(1<<t)-1;for(int v=1;v<=len&&len+fac*v<=(int)h.limit;v++)if(h.cnt[len+fac*v])jobs.emplace_back(t,v);}
 if(jobs.empty())continue;int full=(1<<n)-1;rk[0]=1;for(int s=1;s<=full;s++){int r=s&(s-1);rk[s]=rk[r]+rk[r&~adj[__builtin_ctz(s)]];}assert(len==rk[full]);
 vector<vector<int>> by(len+1);for(int si=0;si<len;si++)by[rk[full^ind[si]]].push_back(ind[si]);
 for(auto [t,v]:jobs){int a=len+((1<<t)-1)*v;for(int s:by[v]){if(!h.cnt[a])break;for(int i=0;i<len;i++){int q=ind[i],d=rk[full^q],e=rk[full^(s|q)];h.hit(a,d+((1<<t)-1)*e);if(!(s&q))for(int l=1;l<=t;l++)h.hit(a,d+((1<<(t-l))-1)*e);}}}
 }h.io(fopen(argv[3],"wb"),true);}
 else assert(false);}
 h.stats();}
