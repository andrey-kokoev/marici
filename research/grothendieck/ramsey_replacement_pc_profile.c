// Linux x86-64, single-threaded: link alongside the worker with -g -no-pie.
// PROFILE_HIST names the output. SIGUSR1 saves a partial profile and exits 75.
#define _GNU_SOURCE
#include <signal.h>
#include <ucontext.h>
#include <stdint.h>
#include <stdlib.h>
#include <stdio.h>
#include <sys/time.h>
#include <unistd.h>
#include <fcntl.h>
#include <errno.h>
extern char __executable_start[],etext[];
static uint32_t *hist;
static size_t count;
static int fd;
static void sample(int sig,siginfo_t *info,void *ctx){
    uintptr_t pc=((ucontext_t*)ctx)->uc_mcontext.gregs[REG_RIP];
    uintptr_t i=pc-(uintptr_t)__executable_start;
    ++hist[i<count-1?i:count-1];
}
static void save(void){
    struct itimerval off={0};setitimer(ITIMER_PROF,&off,NULL);
    char *p=(char*)hist;size_t n=count*sizeof(*hist);
    while(n){ssize_t w=write(fd,p,n);if(w<0&&errno==EINTR)continue;if(w<=0)_exit(74);p+=w;n-=w;}
    if(close(fd))_exit(74);
}
static void stop(int sig){save();_exit(75);}
__attribute__((constructor)) static void setup(void){
    const char *path=getenv("PROFILE_HIST");if(!path)return;
    count=(uintptr_t)etext-(uintptr_t)__executable_start+1;hist=calloc(count,sizeof(*hist));fd=open(path,O_CREAT|O_EXCL|O_WRONLY,0600);
    if(!hist||fd<0){perror("profile setup");exit(1);}
    struct sigaction sa={0};sa.sa_sigaction=sample;sa.sa_flags=SA_SIGINFO|SA_RESTART;sigaction(SIGPROF,&sa,NULL);
    struct sigaction sb={0};sb.sa_handler=stop;sigaddset(&sb.sa_mask,SIGPROF);sigaction(SIGUSR1,&sb,NULL);
    struct itimerval it={{0,1900},{0,1900}};atexit(save);if(setitimer(ITIMER_PROF,&it,NULL))abort();
}
