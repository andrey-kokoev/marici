// Search graph6 for one reducible witness for each target a:b. Positive hits
// are certificates by themselves; this search need not exhaust the catalogue.
#define REPLACEMENT_NO_MAIN
#include "ramsey_replacement_shard.cpp"
int main(int argc,char**argv){
    assert(argc>1);vector<pair<int,int>> targets;
    for(int i=1;i<argc;i++){string t=argv[i];auto p=t.find(':');assert(p!=string::npos);targets.emplace_back(stoi(t.substr(0,p)),stoi(t.substr(p+1)));}
    Test z;ios::sync_with_stdio(false);cin.tie(nullptr);string g;
    while(!targets.empty() && getline(cin,g)){
        int n=g[0]-63,full=(1<<n)-1;assert(n<=14 && n>0);fill(z.adj,z.adj+n,0);int j=0;
        for(int v=1;v<n;v++)for(int u=0;u<v;u++,j++)if(((g[1+j/6]-63)>>(5-j%6))&1){z.adj[v]|=1<<u;z.adj[u]|=1<<v;}
        int len=1;z.sets[0]=0;
        for(int v=0;v<n;v++){int end=len;for(int h=0;h<end;h++)if(!(z.adj[v]&z.sets[h]))z.sets[len++]=z.sets[h]|(1<<v);}
        if(none_of(targets.begin(),targets.end(),[&](auto p){return p.first==len;}))continue;
        bool easy=false;for(int v=0;v<n;v++)if(__builtin_popcount((unsigned)z.adj[v])<=2 || find(z.adj,z.adj+v,z.adj[v])!=z.adj+v)easy=true;
        if(!easy){int reach=1,q=1;while(q){int v=__builtin_ctz(q);q&=q-1;int more=z.adj[v]&~reach;q|=more;reach|=more;}if(reach==full)continue;}
        fill(z.memo,z.memo+full+1,0);z.memo[0]=1;
        for(int h=0;h<len;h++){auto p=make_pair(len,z.rank(full^z.sets[h]));auto it=find(targets.begin(),targets.end(),p);if(it!=targets.end()){cout<<p.first<<' '<<p.second<<' '<<g<<' '<<z.sets[h]<<endl;targets.erase(it);}}
    }
}
