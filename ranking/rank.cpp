// Exact adaptive tournament optimization. C++17, no external library.
// g++ -O3 -std=c++17 rank.cpp -o rank
// ./rank 4 31   or   ./rank 5 20
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <numeric>
#include <unordered_map>
#include <vector>
#include <cstdint>
using namespace std;
using U=uint64_t;
struct Value { U full, top; };
constexpr int MAXN=31;
template<int K> struct Solver{
    static constexpr int D=K*(K-1)/2;
    using State=array<int,D>;
    using Perm=array<int,K>;
    int id[K][K]={};
    vector<Perm> orders;
    unordered_map<U,Value> memo[MAXN+1];
    Solver(){
        int z=0;
        for(int a=0;a<K;a++) for(int b=a+1;b<K;b++) id[b][a]=id[a][b]=z++;
        Perm p; iota(p.begin(),p.end(),0);
        do{orders.push_back(p);}while(next_permutation(p.begin(),p.end()));
    }
    // Pairwise net wins, upper triangle. Any relabeling preserves both objectives.
    int margin(const State &d,int a,int b)const {
        return a<b ? d[id[a][b]] : -d[id[a][b]];
    }
    U key(const State &d)const{
        int score[K]={},degree[K]={};
        Perm p;
        for(int a=0;a<K;a++){
            p[a]=a;
            for(int b=a+1;b<K;b++){
                int v=d[id[a][b]]; score[a]+=v;score[b]-=v;
                degree[a]+=abs(v); degree[b]+=abs(v);
            }
        }
        // Ties may leave equivalent states in cache. Never merges inequivalent ones.
        for(int a=0;a<K;a++)score[a]=score[a]*64+degree[a];
        auto cmp=[&](int a,int b){return score[a]<score[b];};
        sort(p.begin(),p.end(),cmp);
        U best=~U(0);
        auto pack=[&](){
            U z=0;
            for(int a=0;a<K;a++) for(int b=a+1;b<K;b++)
                 z=(z<<6) | U(31+margin(d,p[a],p[b]));
            best=min(best,z);
        };
        bool tied=false;
        for(int a=1;a<K;a++) if(score[p[a]]==score[p[a-1]]) tied=true;
        if(!tied) {pack();return best;}
        auto permute=[&](auto&& self,int i)->void{
            if(i==K){pack();return;}
            int j=i+1;
            while(j<K && score[p[j]]==score[p[i]]) ++j;
            sort(p.begin()+i,p.begin()+j);
            do{self(self,j);}while(next_permutation(p.begin()+i,p.begin()+j));
        };
        permute(permute,0);
        return best;
    }
    Value terminal(const State &d,int n)const{
        U count[K]={},best=0;
        for(auto &p:orders){
            int s=n;
            for(int i=0;i<K;i++)for(int j=i+1;j<K;j++) s+=margin(d,p[i],p[j]);
            assert((s%2)==0 && s>=0 && s<=2*n);
            U w=U(1)<<(s/2);
            count[p[0]]+=w;
            best=max(best,w);
        }
        return {best,*max_element(count,count+K)};
    }
    Value solve(State &d,int n,int left){
        U z=key(d);
        auto &t=memo[left];
        auto it=t.find(z);
        if(it!=t.end())return it->second;
        Value r{0,0};
        if(left==0)r=terminal(d,n);
        else for(int e=0;e<D;e++){
            d[e]++; Value u=solve(d,n,left-1);
            d[e]-=2;Value v=solve(d,n,left-1);
            d[e]++;
            r.full=max(r.full,u.full+v.full);
            r.top=max(r.top,u.top+v.top);
        }
        t.emplace(z,r);
        return r;
    }
    static void ratio(U a,U b){U g=gcd(a,b); cout<<a/g<<"/"<<b/g;}
    // The history uses 0 for the first player winning, 1 for the second.
    // All names here are original player numbers, never the labels used in key().
    void guide(int n,bool top){
        State d{}; int left=n;
        for(;left>0;--left){
            U best=0;int choice=-1;
            for(int e=0;e<D;e++){
                d[e]++; Value u=solve(d,n,left-1);
                d[e]-=2;Value v=solve(d,n,left-1);
                d[e]++;
                U value=top ? u.top+v.top : u.full+v.full;
                if(value>best){best=value;choice=e;}
            }
            Value parent=solve(d,n,left);
            assert(best==(top? parent.top:parent.full));
            for(int i=0;i<K;i++)for(int j=i+1;j<K;j++)if(id[i][j]==choice)
                cout<<"Game "<<n-left+1<<": "<<char('A'+i)<<" vs "<<char('A'+j)<<"  (winner 0=first, 1=second)"<<endl;
            int h; if(!(cin>>h)|| (h!=0 && h!=1))return;
            d[choice]+=h==0?1:-1;
        }
        Perm order{};U best=0,weights[K]={};
        for(auto &p:orders){
            int s=n;
            for(int i=0;i<K;i++)for(int j=i+1;j<K;j++)s+=margin(d,p[i],p[j]);
            U w=U(1)<<(s/2);weights[p[0]]+=w;
            if(w>best){best=w;order=p;}
        }
        if(top)cout<<"Top: "<<char('A'+(max_element(weights,weights+K)-weights));
        else{cout<<"Ranking: ";for(int i:order)cout<<char('A'+i)<<' ';}
        cout<<endl;
    }
    void run(int n,int mode){
        State d{};auto r=solve(d,n,n);
        U den=orders.size();for(int i=0;i<n;i++)den*=3;
        U count=0;
        for(auto &t:memo) count+=t.size();
        cout<<K<<","<<n<<",";ratio(r.full,den);cout<<",";ratio(r.top,den);cout<<","<<count<<endl;
        if(mode) guide(n,mode==2);
    }
};
int main(int argc,char **argv){
    if(argc!=3 && argc!=4)return 1;
    int mode=argc==4 ? atoi(argv[3]) : 0;
    int k=atoi(argv[1]),n=atoi(argv[2]);
    if(n<0||n>MAXN)return 1;
    if(k==3)Solver<3>().run(n,mode);
    else if(k==4)Solver<4>().run(n,mode);
    else if(k==5 && n<=20)Solver<5>().run(n,mode);
    else return 1;
}
