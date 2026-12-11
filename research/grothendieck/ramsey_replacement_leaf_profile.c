// Compile instead of ramsey_replacement_prune.c for an instrumented target scan.
// Measure the entire leaf callback, not just its batchable subset. The measured
// interval includes clock overhead. Prefix computations in skip() remain on CPU.
#define _POSIX_C_SOURCE 200809L
#include <time.h>
#define observe leaf_body
#define finish original_finish
#include "ramsey_replacement_prune.c"
#undef observe
#undef finish
static unsigned long long calls, leaf_ns;
static unsigned long long now_ns(void){struct timespec t;int rc=clock_gettime(CLOCK_MONOTONIC,&t);assert(rc==0);return 1000000000ull*t.tv_sec+t.tv_nsec;}
void observe(FILE*f,graph*g,int n){unsigned long long start=now_ns();leaf_body(f,g,n);leaf_ns+=now_ns()-start;calls++;}
void finish(nauty_counter n,double cpu){original_finish(n,cpu);fprintf(stderr,"profile leaf_calls=%llu leaf_seconds=%.9f\n",calls,(double)leaf_ns/1e9);}
