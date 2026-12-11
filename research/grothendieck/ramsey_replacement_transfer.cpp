// Stream holes at a target order and certify by exact inversion of a join
// matrix. The old pair table stores an upper bound on its witness order.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <string>
#include <vector>
using namespace std;
struct M{int n,e,p,q,r,s,det;};
constexpr int CAP=20001;static vector<unsigned char> first[CAP];
void hit(int n,int x,int y){if(x>=CAP)return;assert(0<y&&y<=x);if(first[x].empty())first[x].assign(x+1,99);first[x][y]=min((int)first[x][y],n);}
void load(const string& file,int n,bool flags){FILE*f=fopen(file.c_str(),"r");assert(f);int a,b,z;if(flags){unsigned long long rec;assert(fscanf(f,"%d%d%llu",&a,&b,&rec)==3&&a==0&&b==0);while(fscanf(f,"%d%d%d",&a,&b,&z)==3)hit(n,a,b);}else while(fscanf(f,"%d%d",&a,&b)==2)hit(n,a,b);assert(feof(f));fclose(f);}
int main(int argc,char**argv){assert(argc==4);int n=atoi(argv[1]);string root=argv[2];
 load(root+"/run13/old",12,true);for(int i=0;i<32;i++)load(root+"/run13/s"+to_string(i),13,true);
 for(int k:{15,16,17}){load(root+"/run"+to_string(k)+(k==16?"/certfull":"/cert"),k,false);load(root+"/run"+to_string(k)+"/targets",k,false);}
 for(int k=18;k<n;k++){string path=root+"/run"+to_string(k)+"/cert.bin";FILE*f=fopen(path.c_str(),"rb");if(!f)continue;unsigned h[3];assert(fread(h,4,3,f)==3&&h[0]==0x52424731&&h[1]==(unsigned)k);vector<unsigned long long> bits(h[2]/64+1);for(unsigned a=1;a<=h[2];a++){assert(fread(bits.data(),8,a/64+1,f)==a/64+1);if(a>=(unsigned)(1+k+k*(k-1)/2-k*k/4)&&a<CAP)for(unsigned b=k+5;b<=a;b++)if((b==a||b+k<=a)&&!((bits[b/64]>>(b%64))&1))hit(k,a,b);}fclose(f);}
 int k,e,p,q,r,s;ifstream in(argv[3]);assert(in);vector<M> matrices;while(in>>k>>e>>p>>q>>r>>s)matrices.push_back({k,e,p,q,r,s,p*s-q*r});
 sort(matrices.begin(),matrices.end(),[](auto x,auto y){return abs(x.det)<abs(y.det);});
 // Preselect feasible ratio buckets by a loose integer test. The final test
 // still checks the integral solution and the prior witness order.
 array<vector<M>,257> groups;for(auto m:matrices)for(int j=0;j<=256;j++){
 int lo=min(256*m.r/m.p,256*(m.r+m.s)/(m.p+m.q));int hi=max(256*m.r/m.p,256*(m.r+m.s)/(m.p+m.q));if(lo<=j&&j<=hi)groups[j].push_back(m);}
 int a,b;long long found=0;while(scanf("%d%d",&a,&b)==2){for(auto m:groups[256*b/a]){
 int xx=a*m.s-b*m.q,yy=b*m.p-a*m.r;if(m.det<0){xx=-xx;yy=-yy;}if(xx<yy||yy<=0||xx%abs(m.det)||yy%abs(m.det))continue;int x=xx/abs(m.det),y=yy/abs(m.det);if(x>=CAP||first[x].empty())continue;
 if(n==19 && first[x][y]==18 && m.n==1) {
 // The order-18 b4 band used only older graphs, one new isolate, or a
 // final twin class of size >=5. One appended vertex preserves simplicity.
 }else if(first[x][y]+m.n+(m.e?0:1)>n)continue;
 printf("%d %d %d %d %d %d %d %d %d %d %d\n",a,b,m.n,(m.e || (n==19 && first[x][y]==18 && m.n==1)),m.p,m.q,m.r,m.s,x,y,first[x][y]);found++;break;
 }}fprintf(stderr,"%lld transferred\n",found);
}
