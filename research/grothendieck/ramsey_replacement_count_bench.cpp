// Read the same graph6 sample on both systems. Time only in-memory counting.
#define REPLACEMENT_NO_MAIN
#include "ramsey_replacement_shard.cpp"
#include <chrono>
struct Prepared { array<int,12> adj; int bit; };
int main(){
    ios::sync_with_stdio(false);cin.tie(nullptr);
    Test t; vector<Prepared> sample; string g;
    while(getline(cin,g)){
        if(!g.empty() && g.back()=='\r')g.pop_back();
        Prepared p; p.bit=t.decode(g,12);assert(t.n==12);
        copy_n(t.adj,12,p.adj.begin());sample.push_back(p);
    }
    assert(!sample.empty());vector<vector<uint8_t>> flags(4097);
    auto start=chrono::steady_clock::now();
    for(const auto &p:sample){copy_n(p.adj.begin(),12,t.adj);t.count_graph(p.bit,flags);}
    cerr<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<'\n';
    cout<<"0 0 "<<t.processed<<'\n';
    for(int a=1;a<=4096;a++)for(int b=1;b<(int)flags[a].size();b++)if(auto f=flags[a][b])cout<<a<<' '<<b<<' '<<int(f)<<'\n';
}
