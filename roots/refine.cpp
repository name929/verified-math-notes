#include <algorithm>
#include <array>
#include <iostream>
#include <cstdint>
#include <numeric>
using namespace std;
template<int N> struct Solver {
  using Poly = array<int64_t,N>;
  int goal;
  int64_t count[N]={}, total=0, boundcnt[N]={}, firstRemain=0, uncertain=0;
  int variation(const Poly &p){
    int v=0, s=0;
    for(auto x:p)if(x){int t=(x>0?1:-1); v+=s*t<0; s=t;}
    return v;
  }
  void shift(Poly &p){
    for(int j=0;j<N-1;++j)for(int i=N-2;i>=j;--i)p[i]+=p[i+1];
  }
  int split(const Poly &p,Poly &l,Poly &r){
    reverse_copy(p.begin(),p.end(),l.begin());r=p;
    shift(l);shift(r);
    int mult=0;
    while(!r[mult])mult++;
    return mult;
  }
  int refine(const Poly &p,int depth,bool &bad){
    int v=variation(p);
    if(v<2) return v;
    if(depth==5){bad=true;return v;}
    Poly l,r;
    int z=split(p,l,r);
    int a=refine(l,depth+1,bad),b=refine(r,depth+1,bad);
    return z+a+b;
  }
  void run(int threshold){
    goal=threshold;
    Poly a;
    iota(a.begin(),a.end(),1);
    do{
      if(a[0]>a[N-1])continue;
      total++;
      Poly p=a;
      for(int i=1;i<N;i+=2)p[i]=-p[i];
      Poly l,r;
      int z=split(p,l,r);
      int upper=z+variation(l)+variation(r);
      boundcnt[upper]++;
      if(upper<goal)continue;
      firstRemain++;
      bool bad=false;
      int x=refine(l,1,bad),y=refine(r,1,bad);
      int n=z+x+y;
      if(n>=goal){
        if(!bad)count[n]++;
        else {
          uncertain++;
          cout<<N<<" "<<n;
          for(int i=0;i<N;i++)cout<<" "<<a[i];
          cout<<"\n";
        }
      }
    }while(next_permutation(a.begin(),a.end()));
    cerr<<"N "<<N<<", half perms "<<total<<", first remain "<<firstRemain<<", uncertain "<<uncertain<<"\n";
    for(int i=0;i<N;i++)if(boundcnt[i]||count[i])cerr<<i<<" first upper "<<boundcnt[i]<<" exact survivors "<<count[i]<<"\n";
  }
};
int main(){Solver<9>().run(4);Solver<10>().run(5);Solver<11>().run(4);Solver<12>().run(5);}
