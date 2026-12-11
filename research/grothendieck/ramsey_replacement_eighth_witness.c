/* geng callbacks: run -tqd1 n (n<=13), including disconnected graphs.
   Print one adjacency/deletion certificate per requested odd part.
   Prefix pruning uses monotonicity of independent-set density. */
#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <nauty/gtools.h>
#define N 13
static int need[1<<N], remaining, adj[N], rk[1<<N];
static int count_fast(graph *g,unsigned s){
    if(!s)return 1;
    unsigned v=__builtin_clz(s), t=s^((unsigned)1<<(31-v));
    return count_fast(g,t)+count_fast(g,t&~g[v]);
}
int skip(graph*g,int n,int maxn){
    assert(sizeof(graph)==4 && maxn<=N);
    if(n<7||n==maxn)return 0;
    return 8*count_fast(g,~0u<<(32-n))<(1<<n);
}
void observe(FILE*unused,graph*g,int n){
    static int init=0;
    if(!init){FILE*f=fopen(getenv("WANTED"),"r");assert(f);int q;while(fscanf(f,"%d",&q)==1){assert(q>0&&q<(1<<N)&&!need[q]);need[q]=1;remaining++;}fclose(f);init=1;}
    int full=(1<<n)-1;if(8*count_fast(g,~0u<<(32-n))!=full+1)return;
    for(int i=0;i<n;i++){adj[i]=0;for(int j=0;j<n;j++)if(g[i]&(1u<<(31-j)))adj[i]|=1<<j;}
    rk[0]=1;for(int s=1;s<=full;s++){int r=s&(s-1);rk[s]=rk[r]+rk[r&~adj[__builtin_ctz((unsigned)s)]];}
    assert(8*rk[full]==full+1);
    for(int p=0;p<=full;p++){
        int b=rk[full^p],q=b/(b&-b);if(!need[q])continue;
        int valid=1;for(int s=p;s;s&=s-1)if(adj[__builtin_ctz((unsigned)s)]&p){valid=0;break;}
        if(valid){printf("%d %d %d %d",q,n,b,p);for(int i=0;i<n;i++)printf(" %d",adj[i]);puts("");need[q]=0;if(--remaining==0){fflush(stdout);exit(0);}}
    }
}
void finish(nauty_counter n,double cpu){(void)n;(void)cpu;}
