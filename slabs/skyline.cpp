// Independent enumeration using filled column heights and exact volume bounds.
// g++ -O3 -std=c++17 skyline.cpp -o skyline
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
constexpr int S=45;
struct Piece { int k,x,y,h,v; };
struct Solver {
    int n,s,all;
    vector<vector<uint8_t>> feasible;
    vector<vector<Piece>> sizes;
    int h[S][S]={};
    int layers[S+1]={};
    uint64_t visited=0;
    // bit j is set when j units can be tiled using some of a subset of slabs.
    vector<uint64_t> lengths;
    Solver(int n,int s):n(n),s(s),all((1<<n)-1),
        feasible(all+1,vector<uint8_t>(s*s*s+1)),sizes(n),lengths(all+1) {
        lengths[0]=1;feasible[0][0]=1;layers[0]=s*s;
        for(int k=1;k<=n;k++)
          for(int a=k;a<=s;a+=k)for(int b=k;b<=s;b+=k)
            for(int c=k;c<=s;c+=k)if(a==k||b==k||c==k)
              sizes[k-1].push_back({k,a,b,c,a*b*c});
        for(int m=1;m<=all;m++){
            int k=31-__builtin_clz(m)+1,r=m^(1<<(k-1));
            for(int a=0;a<=s;a+=k) lengths[m]|=lengths[r]<<a;
            for(int v=0;v<=s*s*s;v++)if(feasible[r][v]){
                for(int a=k;a<=s;a+=k)for(int b=k;b<=s;b+=k){
                    int u=v+k*a*b;
                    if(u<=s*s*s)feasible[m][u]=1;
                }
            }
        }
    }
    bool possible(int mask,int volume,int z){
        visited++;
        if(!feasible[mask][volume])return false;
        if(!mask)return volume==0;
        while(z<s && !layers[z])++z;
        if(z>=s)return false;
        // At the lowest level choose a northwest corner. Among the corners
        // try one with the smallest product of its two free initial runs.
        int x=-1,y=-1,dx=0,dy=0,score=s*s+1;
        auto can=[&](int l){return bool((lengths[mask]>>l)&1);};
        for(int t=z;t<=s;t++)if(layers[t]&&!can(s-t))return false;
        for(int i=0;i<s;i++)for(int j=0;j<s;j++)if(h[i][j]==z){
            bool corner= (i==0||h[i-1][j]>z) && (j==0||h[i][j-1]>z);
            if(!corner)continue;
            int u=i+1,v=j+1;
            while(u<s && h[u][j]==z)++u;
            while(v<s && h[i][v]==z)++v;
            int a=u-i,b=v-j;
            if(!can(a)||!can(b))return false;
            if(a*b<score){score=a*b;x=i;y=j;dx=a;dy=b;}
        }
        if(x<0) abort();
        for(int u=0;u<n;u++)if(mask&(1<<u)){
            int r=mask^(1<<u);
            for(const Piece &p:sizes[u]){
                if(mask==all && !(p.h<=p.x && p.x<=p.y))continue;
                if(p.x>dx||p.y>dy||p.h>s-z||p.v>volume||!feasible[r][volume-p.v])continue;
                auto rest=[&](int a){return (lengths[r]>>a)&1;};
                if(!rest(dx-p.x)||!rest(dy-p.y)||!rest(s-z-p.h))continue;
                bool flat=true;
                for(int i=x;i<x+p.x&&flat;i++)for(int j=y;j<y+p.y;j++)if(h[i][j]!=z){flat=false;break;}
                if(!flat)continue;
                for(int i=x;i<x+p.x;i++)fill_n(&h[i][y],p.y,z+p.h);
                layers[z]-=p.x*p.y;layers[z+p.h]+=p.x*p.y;
                if(possible(r,volume-p.v,z))return true;
                layers[z]+=p.x*p.y;layers[z+p.h]-=p.x*p.y;
                for(int i=x;i<x+p.x;i++)fill_n(&h[i][y],p.y,z);
            }
        }
        return false;
    }
};
int main(int argc,char **argv){
    if(argc<2||argc>3)return 1;
    int n=atoi(argv[1]);
    if(n<1||n>9)return 1;
    for(int s=n;s<=n*(n+1)/2;s++){
        if(argc==3&&s!=atoi(argv[2]))continue;
        Solver a(n,s);
        bool ok=a.possible(a.all,s*s*s,0);
        cout<<n<<","<<s<<","<<a.visited<<","<<(ok?"YES":"NO")<<endl;
    }
}
