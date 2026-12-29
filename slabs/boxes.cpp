// Search all possible cube sides for one k x ki x kj slab per k=1,...,n.
// Compile with g++ -O3 -std=c++17 boxes.cpp -o boxes
#include <algorithm>
#include <array>
#include <bitset>
#include <iostream>
#include <vector>
#include <cstdlib>
using namespace std;
constexpr int MAXS = 45;
constexpr int MAXN = 9;
using Point = array<int,3>;
struct Box {
    Point lo, hi;
    int k;
};
struct Option {
    Point len;
    int vol;
};
struct Search {
    int n,s;
    vector<Option> options[MAXN];
    Box placed[MAXN];
    vector<bitset<MAXS*MAXS*MAXS+1>> volumes;
    vector<bitset<MAXS*MAXS+1>> areas;
    vector<vector<int>> ways;
    unsigned long long nodes=0;
    Search(int N,int S):n(N),s(S),volumes(1<<n),areas(1<<n),ways(s+1) {
        for(int k=1;k<=n;k++)for(int i=k;i<=s;i+=k)for(int j=i;j<=s;j+=k){
            Point d={k,i,j};
            do { options[k-1].push_back({d,k*i*j}); } while(next_permutation(d.begin(),d.end()));
        }
        volumes[0][0]=areas[0][0]=1;
        ways[0].push_back(0);
        for(int mask=1;mask<(1<<n);mask++){
            int i=__builtin_ctz(mask),k=i+1,other=mask^(1<<i);
            areas[mask]=areas[other];
            for(int a=k;a<=s;a+=k) for(int b=a;b<=s;b+=k){
                volumes[mask]|=volumes[other]<<(k*a*b);
                areas[mask]|=areas[other]<<(a*b);
            }
        }
        // Inclusion-minimal supports for a tiling of a line segment.
        for(int d=1;d<=s;d++)for(int k=1;k<=n;k++)for(int a=k;a<=d;a+=k){
            int e=1<<(k-1);
            for(int m:ways[d-a]) if(!(m&e)){
                int u=m|e;
                auto &w=ways[d];
                if(any_of(w.begin(),w.end(),[&](int q){return (q&u)==q;}))continue;
                w.erase(remove_if(w.begin(),w.end(),[&](int q){return (q&u)==u;}),w.end());
                w.push_back(u);
            }
        }
    }
    bool rays(int mask,int dx,int dy,int dz) const {
        for(int a:ways[dx])if((mask&a)==a)
        for(int b:ways[dy])if(((mask^a)&b)==b)
        for(int c:ways[dz])if(((mask^a^b)&c)==c) return true;
        return false;
    }
    // Every perpendicular unit slice must be completable by the unused slabs.
    bool slices(int m,int count) const {
        for(int axis=0;axis<3;axis++){
            int delta[MAXS+1]={};
            for(int i=0;i<count;i++){
                auto &b=placed[i];
                int j=(axis+1)%3,k=(axis+2)%3;
                int a=(b.hi[j]-b.lo[j])*(b.hi[k]-b.lo[k]);
                delta[b.lo[axis]]+=a;delta[b.hi[axis]]-=a;
            }
            int free=s*s;
            for(int j=0;j<s;j++){
                free-=delta[j];
                if(!areas[m][free])return false;
            }
        }
        return true;
    }
    bool solve(int m,int remaining,int used){
        nodes++;
        if(!m)return remaining==0;
        if(!volumes[m][remaining] || !slices(m,used))return false;
        // First empty unit cell, x then y then z (z runs fastest).
        Point p{};
        for(;;){
            int i=0;
            for(;i<used;i++){
                auto &b=placed[i];
                if(b.lo[0]<=p[0] && p[0]<b.hi[0] && b.lo[1]<=p[1] && p[1]<b.hi[1] &&
                   b.lo[2]<=p[2] && p[2]<b.hi[2]) {
                    p[2]=b.hi[2];
                    if(p[2]==s){p[2]=0; if(++p[1]==s){p[1]=0; ++p[0];}}
                    break;
                }
            }
            if(i==used)break;
        }
        Point span={s-p[0],s-p[1],s-p[2]};
        for(int i=0;i<used;i++){
            auto &b=placed[i];
            for(int j=0;j<3;j++){
                int k=(j+1)%3,l=(j+2)%3;
                if(b.lo[j]>p[j] && b.lo[k]<=p[k] && p[k]<b.hi[k] &&
                   b.lo[l]<=p[l] && p[l]<b.hi[l])span[j]=min(span[j],b.lo[j]-p[j]);
            }
        }
        for(int w=m;w;w&=w-1){
            int i=__builtin_ctz(w), rest=m^(1<<i);
            if(i+1>min({span[0],span[1],span[2]}))break;
            for(auto &opt:options[i]){
                auto &d=opt.len;
                if(!used && (d[0]>d[1]||d[1]>d[2]))continue;
                if(d[0]>span[0]||d[1]>span[1]||d[2]>span[2])continue;
                int v=remaining-opt.vol;
                if(v<0||!volumes[rest][v])continue;
                if(!rays(rest,span[0]-d[0],span[1]-d[1],span[2]-d[2]))continue;
                Point end={p[0]+d[0],p[1]+d[1],p[2]+d[2]};
                bool overlap=false;
                for(int j=0;j<used;j++){
                    auto &b=placed[j];
                    if(b.lo[0]<end[0] && b.hi[0]>p[0] && b.lo[1]<end[1] && b.hi[1]>p[1] &&
                       b.lo[2]<end[2] && b.hi[2]>p[2]){overlap=true;break;}
                }
                if(overlap)continue;
                placed[used]={p,end,i+1};
                if(solve(rest,v,used+1))return true;
            }
        }
        return false;
    }
};
int main(int argc,char**argv){
    if(argc!=2)return 1;
    int n=atoi(argv[1]);
    if(n<1||n>MAXN)return 1;
    int T=n*(n+1)/2;
    for(int s=1;s<=T;s++){
        if(s*s*s<T*T)continue;
        Search a(n,s);
        bool ok=a.solve((1<<n)-1,s*s*s,0);
        cout<<n<<","<<s<<","<<a.nodes<<","<<(ok?"YES":"NO")<<endl;
        if(ok)for(int i=0;i<n;i++){
            auto &b=a.placed[i];
            cout<<"# "<<b.k;
            for(int t:b.lo)cout<<" "<<t;
            for(int t:b.hi)cout<<" "<<t;
            cout<<endl;
        }
    }
}
