// Usage: seed17 RUN16 CERT HOLES LIMIT [checked lifts ...]. Text pair files.
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <sstream>
#include <string>
using namespace std;
static uint8_t known[8192][8192];
int main(int argc,char**argv){assert(argc>=5);int limit=atoi(argv[4]);assert(limit<8192);
 for(string name:{"certfull","targets"}){ifstream f(string(argv[1])+"/"+name);assert(f);int a,b;while(f>>a>>b){assert(a<8192&&b>0&&b<=a);known[a][b]=1;if(2*a<8192)known[2*a][b]=known[2*a][2*b]=1;}assert(f.eof());}
 for(int i=5;i<argc;i++){ifstream f(argv[i]);assert(f);int a,b,s,t,q;string g;while(f>>a>>b>>g>>s>>t>>q){assert(0<b&&b<=a&&a<8192);known[a][b]=1;}assert(f.eof());}
 FILE*c=fopen(argv[2],"w"),*h=fopen(argv[3],"w");assert(c&&h);int first=0,count=0;
 for(int a=1;a<8192;a++)for(int b=1;b<=a;b++){if(known[a][b])fprintf(c,"%d %d\n",a,b);else if(82<=a&&a<=limit&&(b==a||(b>=22&&b<=a-17))){if(!first)first=a;fprintf(h,"%d %d\n",a,b);count++;}}
 assert(!fclose(c)&&!fclose(h));fprintf(stderr,"%d holes; first: %d\n",count,first);
}
