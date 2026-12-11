// Compare the same parent subtrees, not two equal-duration slices of a search.
// Single-process geng, no residue splitting. Keep ancestor pruning at 6049;
// apply TEST_CUTOFF starting at the selected parent depth. Not a full scan.
#define skip original_skip
#include "ramsey_replacement_prune.c"
#undef skip
static unsigned parents,lo,hi,anchor;
static uint64_t parent_hash=14695981039346656037ull;
int skip(graph*g,int n,int maxn){
    if(!anchor){anchor=atoi(getenv("PILOT_DEPTH"));lo=atoi(getenv("PILOT_FIRST"));hi=atoi(getenv("PILOT_LAST"));assert(anchor>=11&&anchor<maxn&&lo>=1&&lo<=hi);}
    if(n==anchor){
        if(++parents>hi){fprintf(stderr,"pilot parents=%u..%u frontier_hash=%016llx\n",lo,hi,(unsigned long long)parent_hash);finish(0,0);exit(0);}
        if(parents<lo)return 1;
        for(int j=0;j<n;j++)parent_hash=(parent_hash^g[j])*1099511628211ull;
    }
    if(n>=10 && n<anchor){if(!cutoff)load(g,n);int save=cutoff;cutoff=6049;int result=original_skip(g,n,maxn);cutoff=save;return result;}
    return original_skip(g,n,maxn);
}
