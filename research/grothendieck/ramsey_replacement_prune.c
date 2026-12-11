/* nauty geng callbacks, compile with WORDSIZE=32 MAXN=32. Target order 15.
   CERT is a text file of positive a b pairs already realized on fewer vertices
   or by a reducible target-order graph. Invalid/missing input is fatal.
   Output: pairs outside that certificate from irreducible target graphs. */
#include <assert.h>
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <nauty/gtools.h>
#ifndef ORDER
#define ORDER 15
#endif
#if ORDER>=18
#define CAP (1+(1u<<ORDER))
#elif ORDER==17
#define CAP 8192
#else
#define CAP 4096
#endif
#if ORDER>=18
static uint64_t **holes,*out[CAP];static uint32_t limit;
#else
static unsigned char cert[CAP][CAP],out[CAP][CAP];
#endif
static unsigned adj[ORDER],sets[1<<ORDER];static unsigned memo[1<<ORDER];
static unsigned stamp[1<<ORDER],epoch[ORDER],rows[ORDER];static int cutoff;
#if ORDER>=18
static int shadow,highonly,depth,mindegree;static unsigned char *bseen,*wanted;
#endif
static void init(void){
    const char *path=getenv("CERT");assert(path);FILE*f=fopen(path,"rb");assert(f);
#if ORDER>=18
    uint32_t hdr[3];assert(fread(hdr,4,3,f)==3);assert(hdr[0]==0x52424731&&hdr[1]==ORDER);limit=hdr[2];assert(limit<(1u<<ORDER));
    holes=calloc(limit+1,sizeof(*holes));assert(holes);cutoff=limit;
    for(uint32_t a=1;a<=limit;a++){int words=1+a/64;holes[a]=malloc(8*words);assert(holes[a]&&fread(holes[a],8,words,f)==(size_t)words);if(a<=(unsigned)cutoff)for(int j=0;j<words;j++)if(holes[a][j]){cutoff=a-1;break;}}
    assert(fgetc(f)==EOF&&cutoff>0);fclose(f);
#ifdef CUTOFF_EXPERIMENT
    const char *s=getenv("TEST_CUTOFF");assert(s && atoi(s)>0 && atoi(s)<=cutoff);cutoff=atoi(s);
    assert(!getenv("HIGH_ONLY") && !getenv("REMOVED"));
#endif
    const char *r=getenv("REMOVED");shadow=r?atoi(r):0;assert(0<=shadow && shadow<ORDER);
    depth=ORDER-shadow;mindegree=shadow>=3?0:3-shadow;
    highonly=getenv("HIGH_ONLY")!=NULL;if(highonly&&!shadow)cutoff=limit;
    if(shadow){bseen=calloc(limit+1,1);wanted=calloc(limit+1,1);assert(bseen&&wanted);cutoff=limit;
        for(unsigned a=1;a<=limit;a++)for(unsigned j=0;j<=a/64;j++){uint64_t w=holes[a][j];while(w){unsigned b=64*j+__builtin_ctzll(w);w&=w-1;if(b<a){wanted[b]=1;if((int)b<=cutoff)cutoff=b-1;}}}
        assert(cutoff>0);
    }
#else
    int a,b;while(fscanf(f,"%d%d",&a,&b)==2){assert(a>=b && b>=1);if(a<CAP)cert[a][b]=1;}assert(feof(f));fclose(f);
    // Mantel gives a>=1+15+105-56=65. For nonempty P in a twin-free
    // graph of minimum degree 3, b>=20 and a-b>=15 (see proof note).
    assert(ORDER>=15 && ORDER<=17);
    int start=1+ORDER+ORDER*(ORDER-1)/2-ORDER*ORDER/4;
    for(a=start;a<CAP && cert[a][a];a++){for(b=ORDER+5;b<=a-ORDER;b++)if(!cert[a][b])break;if(b<=a-ORDER)break;}
    cutoff=a-1;assert(cutoff>=start);
#endif
}
// Bits in nauty and in the subset DP use opposite orders. Order g[0]..g[n-1]
// stays fixed when geng appends vertices. Cache ranks on unchanged prefixes.
static unsigned rev[256];
static void load(graph *g,int n){
    if(!cutoff){init();for(unsigned x=0;x<256;x++)for(int j=0;j<8;j++)rev[x]|=((x>>j)&1)<<(7-j);}
    int changed=0;
    for(int v=0;v<n;v++){
        unsigned x=g[v];assert(sizeof(graph)==4);adj[v]=rev[x>>24]|(rev[(x>>16)&255]<<8);
#if ORDER>16
        adj[v]|=rev[(x>>8)&255]<<16;
#endif
        unsigned r=adj[v]&((1u<<v)-1);changed|=r!=rows[v];rows[v]=r;
        if(changed || epoch[v]==0){epoch[v]++;assert(epoch[v]);}
    }
    // Any later reintroduction of a longer prefix must invalidate its cache
    // if a lower row changed during a short call, even if its own row agrees.
    if(changed)for(int v=n;v<ORDER;v++){epoch[v]++;assert(epoch[v]);}
}
static int rankset(unsigned s){if(!s)return 1;int v=31-__builtin_clz(s);if(stamp[s]!=epoch[v]){unsigned t=s^(1u<<v);memo[s]=rankset(t)+rankset(t&~rows[v]);stamp[s]=epoch[v];}return memo[s];}
#ifdef SEARCH_PROGRESS
#include <time.h>
static unsigned long long visits,leaves;
static time_t last_report;
static void progress(int n){
    if((++visits & 4095)!=1)return;
    time_t now=time(NULL);
    if(now-last_report>=30){
        fprintf(stderr,"progress utc_epoch=%lld callbacks=%llu leaves=%llu depth=%d\n",
                (long long)now,visits,leaves,n);fflush(stderr);last_report=now;
    }
}
#endif
int skip(graph*g,int n,int maxn){
#ifdef SEARCH_PROGRESS
    progress(n);
#endif
    if(n<(ORDER>=16?10:12) || n==maxn)return 0;
    load(g,n);
#if ORDER>=18
    assert(maxn==depth);int req=mindegree;
#else
    assert(maxn==ORDER);int req=3;
#endif
    int t=maxn-n,D=0;unsigned full=(1u<<n)-1,low[4]={0};
    for(int v=0;v<n;v++){int d=__builtin_popcount(adj[v]);if(d+t<req)return 1;if(d>D)D=d;if(d<req)low[req-d]|=1u<<v;}
    int I=rankset(full);if((I<<t)<=cutoff)return 1;
#if ORDER>=16
    // A prefix independent set containing a vertex still missing j neighbors
    // can extend in at most 2^(t-j) ways. Count by the maximum such deficit.
    int bound=0,prev=0;unsigned mask=full&~(low[1]|low[2]|low[3]);
    for(int j=0;j<=3 && j<=t;j++){mask|=low[j];int z=rankset(mask);bound+=(z-prev)<<(t-j);prev=z;}
    if(bound<=cutoff)return 1;
    // geng appends a maximum-degree vertex (its existing degree lower
    // bound cannot decrease). If the *first selected* new label is j,
    // zero-based, its neighbors include at least max(0,D-j) old vertices.
    // They form an independent set. Use the largest possible deletion rank.
    int upper=I;for(int j=0;j<t;j++){
        int l=D>j?D-j:0,cap=1<<(n-l),cap2=I-((1<<l)-1);
        if(cap>cap2)cap=cap2;upper+=cap<<(t-1-j);
    }if(upper<=cutoff)return 1;
    int max[ORDER+1]={0},safe[ORDER+1]={0},length=1;unsigned top=0;
    for(int v=0;v<n;v++)if(__builtin_popcount(adj[v])==D)top|=1u<<v;
    sets[0]=0;
    for(int v=0;v<n;v++){int end=length;for(int i=0;i<end;i++)if(!(sets[i]&rows[v]))sets[length++]=sets[i]|(1u<<v);}
    assert(length==I);
    for(int i=0;i<length;i++){unsigned s=sets[i];int l=__builtin_popcount(s);if(l>D+1 || l+t<=D)continue;
        int z=rankset(full^s);if(z>max[l])max[l]=z;if(!(s&top)&&z>safe[l])safe[l]=z;}
    upper=I;for(int j=0;j<t;j++)upper+=(D>j?max[D-j]:I)<<(t-1-j);
    if(upper<=cutoff)return 1;
#if ORDER>=18
    // Split by the LAST selected new vertex j. If l earlier new vertices
    // are its neighbors, they are excluded, leaving only j-l binary choices.
    // At birth its degree >=D, and if equal to D it cannot meet an old
    // vertex of degree D. Count the old part on the corresponding deletion.
    upper=I;for(int j=0;j<t;j++){int best=0;for(int l=0;l<=j;l++){
        int u=I;if(l<=D){int a=D-l;u=safe[a]>max[a+1]?safe[a]:max[a+1];}
        int z=u<<(j-l);if(z>best)best=z;}upper+=best;}
#endif
    return upper<=cutoff;
#else
    return 0;
#endif
}
void observe(FILE*unused,graph*g,int n){
#ifdef SEARCH_PROGRESS
    leaves++;
#endif
    (void)unused;
#if ORDER>=18
    if(!cutoff)load(g,n);
    if(shadow){assert(n==depth);load(g,n);unsigned full=(1u<<n)-1;int b=rankset(full);
        if((unsigned)b>limit || !wanted[b] || bseen[b])return;
        // A class of identical old neighborhoods must be separated by
        // distinct subsets of the deleted independent set. Low degrees
        // further require enough of those new neighbors.
        for(int v=0;v<n;v++){int size=0;for(int j=0;j<n;j++)size+=g[j]==g[v];int d=__builtin_popcount(adj[v]);int cap=1<<shadow;
            if(d<3)cap--;if(d<2)cap-=shadow;if(d<1)cap-=shadow*(shadow-1)/2;if(cap<size)return;}
        bseen[b]=1;return;}
#endif
    assert(n==ORDER);for(int i=1;i<n;i++)for(int j=0;j<i;j++)if(g[i]==g[j])return;
    load(g,n);unsigned full=(1u<<n)-1;int a=rankset(full);if(a<=cutoff)return;
    if(a>=CAP){fprintf(stderr,"increase CAP: %d\n",a);abort();}
    int len=1;sets[0]=0;
    for(int v=0;v<n;v++){int end=len;for(int h=0;h<end;h++)if(!(rows[v]&sets[h]))sets[len++]=sets[h]|(1u<<v);}
    assert(a==len);
    for(int h=0;h<len;h++){int b=rankset(full^sets[h]);
#if ORDER>=18
        if((unsigned)a>limit || ((holes[a][b/64]>>(b%64))&1)){
            if(!out[a]){out[a]=calloc(1+a/64,8);assert(out[a]);}out[a][b/64]|=1ull<<(b%64);
        }
#else
        if(!cert[a][b])out[a][b]=1;
#endif
    }
}
void finish(nauty_counter nout,double cpu){(void)nout;(void)cpu;
#ifdef SEARCH_PROGRESS
    fprintf(stderr,"total callbacks=%llu leaves=%llu\n",visits,leaves);
#endif
#if ORDER>=18
    if(shadow){for(unsigned b=1;b<=limit;b++)if(bseen[b])printf("%u\n",b);return;}
    for(int a=1;a<CAP;a++)if(out[a])for(int b=1;b<=a;b++)if((out[a][b/64]>>(b%64))&1)printf("%d %d\n",a,b);
#else
    for(int a=1;a<CAP;a++)for(int b=1;b<=a;b++)if(out[a][b])printf("%d %d\n",a,b);
#endif
}
